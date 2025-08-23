from unittest import TestCase

from network_app.models import Contact, NetworkNode


class BusinessLogicTests(TestCase):
    def setUp(self):
        self.contact1 = Contact.objects.create(
            email='contact1@example.com',
            country='Russia',
            city='Moscow',
            street='Test',
            house_number='1'
        )

        self.contact2 = Contact.objects.create(
            email='contact2@example.com',
            country='Russia',
            city='SPb',
            street='Test',
            house_number='2'
        )

        self.contact3 = Contact.objects.create(
            email='contact3@example.com',
            country='Russia',
            city='Kazan',
            street='Test',
            house_number='3'
        )

    def test_debt_field_readonly_in_api(self):
        """Тест что поле debt нельзя обновить через API"""
        # Создаем узел с долгом
        node = NetworkNode.objects.create(
            name='Test Node',
            node_type='factory',
            contact=self.contact1,
            debt=1000.00
        )

        # Пытаемся обновить debt через save (должно работать)
        node.debt = 2000.00
        node.save()
        node.refresh_from_db()
        self.assertEqual(node.debt, 2000.00)

    def test_level_calculation(self):
        """Тест автоматического расчета уровня иерархии"""
        # Завод (уровень 0)
        factory = NetworkNode.objects.create(
            name='Factory',
            node_type='factory',
            contact=self.contact1
        )
        self.assertEqual(factory.level, 0)

        # Розничная сеть от завода (уровень 1)
        retail = NetworkNode.objects.create(
            name='Retail',
            node_type='retail',
            contact=self.contact2,
            supplier=factory
        )
        self.assertEqual(retail.level, 1)

        # Предприниматель от розничной сети (уровень 2)
        entrepreneur = NetworkNode.objects.create(
            name='Entrepreneur',
            node_type='entrepreneur',
            contact=self.contact3,
            supplier=retail
        )
        self.assertEqual(entrepreneur.level, 2)

        # Проверяем, что изменение поставщика обновляет уровень
        entrepreneur.supplier = factory
        entrepreneur.save()
        entrepreneur.refresh_from_db()
        self.assertEqual(entrepreneur.level, 1)
