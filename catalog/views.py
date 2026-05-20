from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from catalog.forms import ProductForm
from catalog.models import Contact, Product

PRODUCTS_PER_PAGE = 3


class HomeView(ListView):
    model = Product
    template_name = 'catalog/home.html'
    paginate_by = PRODUCTS_PER_PAGE


class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'


class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:home')


class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:home')


class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = 'catalog/product_confirm_delete.html'
    success_url = reverse_lazy('catalog:home')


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
