from unittest import TestCase
from django.contrib.admin.sites import AdminSite
from django.contrib.messages.storage import default_storage
from django.http import HttpRequest
from django.contrib.sessions.middleware import SessionMiddleware

from network_app.admin import NetworkNodeAdmin
from network_app.models import Contact, NetworkNode


class MockRequest(HttpRequest):
    def __init__(self):
        super().__init__()
        # Добавляем необходимые атрибуты для сообщений
        self.session = {}
        self._messages = default_storage(self)


class MockSuperUser:
    def has_perm(self, perm):
        return True


class AdminTests(TestCase):
    def setUp(self):
        self.site = AdminSite()

        # Создаем РАЗНЫЕ контакты для каждого узла
        self.contact1 = Contact.objects.create(
            email='admin@example.com',
            country='Russia',
            city='Moscow',
            street='Admin',
            house_number='1'
        )

        self.contact2 = Contact.objects.create(
            email='supplier@example.com',
            country='Russia',
            city='St. Petersburg',
            street='Supplier',
            house_number='2'
        )

        self.contact3 = Contact.objects.create(
            email='node@example.com',
            country='Russia',
            city='Kazan',
            street='Node',
            house_number='3'
        )

        self.supplier = NetworkNode.objects.create(
            name='Supplier',
            node_type='factory',
            contact=self.contact1
        )

        self.node = NetworkNode.objects.create(
            name='Test Node',
            node_type='retail',
            contact=self.contact2,
            supplier=self.supplier,
            debt=5000.00
        )

    def test_admin_clear_debt_action(self):
        """Тест admin action для очистки задолженности"""
        admin = NetworkNodeAdmin(NetworkNode, self.site)

        # Создаем новый request для этого теста
        test_request = MockRequest()
        test_request.user = MockSuperUser()

        # Проверяем что долг существует
        self.assertEqual(self.node.debt, 5000.00)

        # Вызываем action
        queryset = NetworkNode.objects.filter(id=self.node.id)
        admin.clear_debt(test_request, queryset)

        # Проверяем что долг очищен
        self.node.refresh_from_db()
        self.assertEqual(self.node.debt, 0.00)

    def test_admin_supplier_link(self):
        """Тест ссылки на поставщика в админке"""
        admin = NetworkNodeAdmin(NetworkNode, self.site)
        supplier_link = admin.supplier_link(self.node)
        self.assertIn('href', supplier_link)
        self.assertIn(str(self.supplier.id), supplier_link)

    def tearDown(self):
        # Очищаем данные после тестов
        NetworkNode.objects.all().delete()
        Contact.objects.all().delete()
