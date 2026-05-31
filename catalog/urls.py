from django.urls import path

from catalog import views

app_name = 'catalog'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('categories/<int:category_id>/products/', views.CategoryProductsView.as_view(), name='category_products_by_id'),
    path('categories/<slug:category_slug>/products/', views.CategoryProductsView.as_view(), name='category_products_by_slug'),
    path('products/create/', views.ProductCreateView.as_view(), name='product_create'),
    path('products/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('products/<int:pk>/edit/', views.ProductUpdateView.as_view(), name='product_update'),
    path('products/<int:pk>/delete/', views.ProductDeleteView.as_view(), name='product_delete'),
    path('products/<int:pk>/unpublish/', views.ProductUnpublishView.as_view(), name='product_unpublish'),
    path('contacts/', views.ContactsView.as_view(), name='contacts'),
]
