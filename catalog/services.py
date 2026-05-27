from django.conf import settings
from django.core.cache import cache
from django.http import Http404

from catalog.models import Category, Product


def _get_category(category_id: int | None = None, category_slug: str | None = None) -> Category:
    if category_id is not None:
        category = Category.objects.filter(pk=category_id).first()
        if category is None:
            raise Http404
        return category

    if category_slug is not None:
        category = Category.objects.filter(slug=category_slug).first()
        if category is None:
            raise Http404
        return category

    raise Http404


def get_published_products_for_category(*, category_id: int) -> list[dict]:
    cache_key = f'category_{category_id}'
    cached = cache.get(cache_key)
    if cached is not None:
        return cached

    products = (
        Product.objects.select_related('category')
        .filter(category_id=category_id, is_published=True)
        .order_by('-created_at')
        .values('id', 'name', 'description', 'price', 'image', 'created_at')
    )
    result = list(products)
    cache.set(cache_key, result, timeout=getattr(settings, 'CATEGORY_PRODUCTS_CACHE_TTL_SECONDS', 300))
    return result


def get_category_with_products(
    *,
    category_id: int | None = None,
    category_slug: str | None = None,
) -> tuple[Category, list[dict]]:
    category = _get_category(category_id=category_id, category_slug=category_slug)
    products = get_published_products_for_category(category_id=category.id)
    return category, products

