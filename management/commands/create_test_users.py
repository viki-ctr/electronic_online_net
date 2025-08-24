from django.contrib.auth.models import User
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Создает тестовых пользователей для разработки"

    def handle(self, *args, **options):
        # Активный пользователь
        user1, created = User.objects.get_or_create(
            username="active_user", defaults={"email": "active@example.com", "is_active": True}
        )
        if created:
            user1.set_password("testpass123")
            user1.save()
            self.stdout.write("Создан активный пользователь: active_user/testpass123")

        # Неактивный пользователь
        user2, created = User.objects.get_or_create(
            username="inactive_user", defaults={"email": "inactive@example.com", "is_active": False}
        )
        if created:
            user2.set_password("testpass123")
            user2.save()
            self.stdout.write("Создан неактивный пользователь: inactive_user/testpass123")
