from django.core.management import call_command
from django.core.management.base import BaseCommand

from catalog.models import Category, Contact, Product


class Command(BaseCommand):
    help = 'Удаляет существующие данные и загружает тестовые данные из фикстур'

    def handle(self, *args, **options):
        Product.objects.all().delete()
        Category.objects.all().delete()
        Contact.objects.all().delete()

        call_command('loaddata', 'categories', 'products', 'contacts')

        self.stdout.write(self.style.SUCCESS('Тестовые данные успешно загружены'))
