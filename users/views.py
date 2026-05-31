from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.mail import send_mail
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import FormView, UpdateView

from users.forms import UserLoginForm, UserProfileForm, UserRegisterForm
from users.models import User


class UserRegisterView(FormView):
    template_name = 'users/register.html'
    form_class = UserRegisterForm
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        user = form.save()
        self._send_welcome_email(user)
        messages.success(
            self.request,
            'Регистрация прошла успешно. Войдите, используя email и пароль.',
        )
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Не удалось зарегистрироваться. Исправьте ошибки в форме.')
        return super().form_invalid(form)

    def _send_welcome_email(self, user):
        send_mail(
            subject='Добро пожаловать в SkyStore!',
            message=(
                f'Здравствуйте!\n\n'
                f'Вы успешно зарегистрировались в интернет-магазине SkyStore '
                f'с адресом {user.email}.\n\n'
                f'Теперь вы можете войти в систему и управлять товарами.\n\n'
                f'С уважением,\nкоманда SkyStore'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )


class UserLoginView(FormView):
    template_name = 'users/login.html'
    form_class = UserLoginForm
    success_url = reverse_lazy('catalog:home')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs

    def form_valid(self, form):
        login(self.request, form.get_user())
        messages.success(self.request, 'Вы успешно вошли в систему.')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Не удалось войти. Проверьте email и пароль.')
        return super().form_invalid(form)

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('catalog:home')
        return super().dispatch(request, *args, **kwargs)


class UserLogoutView(View):
    def get(self, request):
        logout(request)
        messages.info(request, 'Вы вышли из системы.')
        return redirect('catalog:home')

    def post(self, request):
        return self.get(request)


class UserProfileView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserProfileForm
    template_name = 'users/profile.html'
    success_url = reverse_lazy('users:profile')

    def get_object(self, queryset=None):
        return self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Профиль успешно обновлён.')
        return super().form_valid(form)
