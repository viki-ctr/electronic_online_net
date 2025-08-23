from django.test import TestCase
from django.contrib.auth.models import User

from network_app.models import Contact, Product, NetworkNode


class BaseTestCase(TestCase):
    def setUp(self):
        # Создаем тестового пользователя
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            is_active=True
        )

        # Создаем тестовые данные
        self.contact1 = Contact.objects.create(
            email='factory@example.com',
            country='Russia',
            city='Moscow',
            street='Lenina',
            house_number='1'
        )

        self.contact2 = Contact.objects.create(
            email='retail@example.com',
            country='Russia',
            city='St. Petersburg',
            street='Nevsky',
            house_number='25'
        )

        self.product1 = Product.objects.create(
            name='Smartphone',
            model='X100',
            release_date='2023-01-15'
        )

        self.product2 = Product.objects.create(
            name='Laptop',
            model='ProBook',
            release_date='2023-03-20'
        )


class ModelTests(BaseTestCase):
    def test_contact_creation(self):
        """Тест создания контакта"""
        contact = Contact.objects.get(email='factory@example.com')
        self.assertEqual(contact.country, 'Russia')
        self.assertEqual(contact.city, 'Moscow')
        self.assertEqual(contact.street, 'Lenina')
        self.assertEqual(contact.house_number, '1')

    def test_product_creation(self):
        """Тест создания продукта"""
        product = Product.objects.get(name='Smartphone')
        self.assertEqual(product.model, 'X100')
        self.assertEqual(str(product.release_date), '2023-01-15')

    def test_network_node_creation(self):
        """Тест создания узла сети без поставщика"""
        node = NetworkNode.objects.create(
            name='Test Factory',
            node_type='factory',
            contact=self.contact1
        )
        node.products.add(self.product1)

        self.assertEqual(node.name, 'Test Factory')
        self.assertEqual(node.node_type, 'factory')
        self.assertEqual(node.level, 0)
        self.assertEqual(node.products.count(), 1)

    def test_network_node_hierarchy(self):
        """Тест иерархии узлов сети"""
        # Создаем завод (уровень 0)
        factory = NetworkNode.objects.create(
            name='Main Factory',
            node_type='factory',
            contact=self.contact1
        )

        # Создаем розничную сеть с поставщиком-заводом (уровень 1)
        retail = NetworkNode.objects.create(
            name='City Retail',
            node_type='retail',
            contact=self.contact2,
            supplier=factory,
            debt=15000.50
        )

        self.assertEqual(factory.level, 0)
        self.assertEqual(retail.level, 1)
        self.assertEqual(retail.supplier, factory)
        self.assertEqual(retail.debt, 15000.50)

    def test_string_representations(self):
        """Тест строковых представлений моделей"""
        contact = Contact.objects.get(email='factory@example.com')
        product = Product.objects.get(name='Smartphone')

        self.assertEqual(str(contact), 'Russia, Moscow, Lenina 1')
        self.assertEqual(str(product), 'Smartphone X100')
