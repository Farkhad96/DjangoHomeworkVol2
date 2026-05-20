"""
Скрипт для выполнения ORM-запросов из задания 5 (для скриншотов).
Запуск: python manage.py shell < scripts/shell_demo.py
или: python scripts/shell_demo.py (из корня проекта с DJANGO_SETTINGS_MODULE)
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from catalog.models import Category, Product

print('=== Создание категорий ===')
cat1, _ = Category.objects.get_or_create(
    name='Веб-приложения',
    defaults={'description': 'Готовые веб-приложения'},
)
cat2, _ = Category.objects.get_or_create(
    name='Микросервисы',
    defaults={'description': 'Шаблоны микросервисов'},
)
print(f'Созданы категории: {cat1}, {cat2}')

print('\n=== Создание продуктов ===')
p1 = Product.objects.create(
    name='Тестовый продукт 1',
    description='Описание тестового продукта',
    category=cat1,
    price=99.99,
)
p2 = Product.objects.create(
    name='Тестовый продукт 2',
    description='Ещё один тестовый продукт',
    category=cat2,
    price=149.50,
)
print(f'Созданы продукты: {p1}, {p2}')

print('\n=== Все категории ===')
for c in Category.objects.all():
    print(f'  {c.id}: {c.name}')

print('\n=== Все продукты ===')
for p in Product.objects.all():
    print(f'  {p.id}: {p.name} — {p.price} ({p.category.name})')

print('\n=== Продукты категории "Веб-приложения" ===')
for p in Product.objects.filter(category=cat1):
    print(f'  {p.name} — {p.price}')

print('\n=== Обновление цены продукта ===')
p1.price = 120.00
p1.save()
print(f'Новая цена {p1.name}: {p1.price}')

print('\n=== Удаление продукта ===')
deleted_name = p2.name
p2.delete()
print(f'Удалён продукт: {deleted_name}')
print(f'Продуктов осталось: {Product.objects.count()}')
