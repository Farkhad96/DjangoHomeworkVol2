from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.cache import cache
from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from catalog.forms import ProductForm
from catalog.models import Contact, Product
from catalog.services import get_category_with_products

PRODUCTS_PER_PAGE = 3


class HomeView(ListView):
    model = Product
    template_name = 'catalog/home.html'
    paginate_by = PRODUCTS_PER_PAGE
    
    def get_queryset(self):
        return super().get_queryset().filter(is_published=True)


class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'

    def get_object(self, queryset=None):
        obj = super().get_object(queryset=queryset)
        if obj.is_published:
            return obj
        if obj.owner_id == self.request.user.id:
            return obj
        if self.request.user.has_perm('catalog.can_unpublish_product'):
            return obj
        raise Http404

    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        if self.object.is_published:
            cache_key = f'product_{self.object.pk}'
            cached_html = cache.get(cache_key)
            if cached_html is not None:
                return HttpResponse(cached_html)

            context = self.get_context_data(object=self.object)
            response = self.render_to_response(context)
            cache.set(
                cache_key,
                response.content,
                timeout=getattr(settings, 'CACHE_TTL_SECONDS', 300),
            )
            return response

        return super().get(request, *args, **kwargs)


class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:home')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class OwnerOrModeratorMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        if obj.owner_id == self.request.user.id:
            return True
        return self.request.user.has_perm('catalog.can_unpublish_product')


class ProductUpdateView(OwnerOrModeratorMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:home')


class ProductDeleteView(OwnerOrModeratorMixin, DeleteView):
    model = Product
    template_name = 'catalog/product_confirm_delete.html'
    success_url = reverse_lazy('catalog:home')


class ProductUnpublishView(LoginRequiredMixin, View):
    def post(self, request, pk: int):
        if not request.user.has_perm('catalog.can_unpublish_product'):
            raise Http404

        product = Product.objects.filter(pk=pk).first()
        if product is None:
            raise Http404

        product.is_published = False
        product.save(update_fields=['is_published'])
        return render(
            request,
            'catalog/product_unpublished.html',
            {'product': product},
        )


class ContactsView(View):
    template_name = 'catalog/contacts.html'

    def get(self, request):
        return render(request, self.template_name, {'contact': Contact.objects.first()})

    def post(self, request):
        return render(
            request,
            self.template_name,
            {
                'contact': Contact.objects.first(),
                'success': True,
                'form_data': {
                    'name': request.POST.get('name', ''),
                    'phone': request.POST.get('phone', ''),
                    'message': request.POST.get('message', ''),
                },
            },
        )


class CategoryProductsView(View):
    template_name = 'catalog/category_products.html'

    def get(self, request, *args, **kwargs):
        category_id = kwargs.get('category_id')
        category_slug = kwargs.get('category_slug')
        category, products = get_category_with_products(
            category_id=category_id,
            category_slug=category_slug,
        )
        return render(
            request,
            self.template_name,
            {'category': category, 'products': products},
        )
