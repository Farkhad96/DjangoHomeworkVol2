from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Создаёт группы и назначает права (модераторы/контент-менеджеры).'

    def handle(self, *args, **options):
        product_moderator, _ = Group.objects.get_or_create(name='Модератор продуктов')

        perms_to_add = []
        perms_to_add.extend(Permission.objects.filter(content_type__app_label='catalog', codename='delete_product'))
        perms_to_add.extend(Permission.objects.filter(content_type__app_label='catalog', codename='change_product'))
        perms_to_add.extend(
            Permission.objects.filter(content_type__app_label='catalog', codename='can_unpublish_product')
        )

        product_moderator.permissions.set(perms_to_add)

        content_manager, _ = Group.objects.get_or_create(name='Контент-менеджер')
        blog_perms = Permission.objects.filter(
            content_type__app_label='blog',
            codename__in=['add_post', 'change_post', 'delete_post'],
        )
        content_manager.permissions.set(blog_perms)

        self.stdout.write(self.style.SUCCESS('Группы и права успешно настроены.'))

