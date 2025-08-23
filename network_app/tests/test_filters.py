from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.contrib.auth.models import User

from network_app.models import Contact, NetworkNode


class FilterTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            is_active=True
        )
        self.client.force_authenticate(user=self.user)

        # Создаем тестовые данные для фильтрации
        contact1 = Contact.objects.create(
            email='russia@example.com',
            country='Russia',
            city='Moscow',
            street='Lenina',
            house_number='1'
        )

        contact2 = Contact.objects.create(
            email='germany@example.com',
            country='Germany',
            city='Berlin',
            street='Haupt',
            house_number='10'
        )

        contact3 = Contact.objects.create(
            email='usa@example.com',
            country='USA',
            city='New York',
            street='Broadway',
            house_number='100'
        )

        # Создаем узлы сети в разных странах
        self.node1 = NetworkNode.objects.create(
            name='Russian Factory',
            node_type='factory',
            contact=contact1
        )

        self.node2 = NetworkNode.objects.create(
            name='German Retail',
            node_type='retail',
            contact=contact2
        )

        self.node3 = NetworkNode.objects.create(
            name='USA Entrepreneur',
            node_type='entrepreneur',
            contact=contact3
        )

    def get_response_data(self, response):
        """Вспомогательный метод для получения данных из response"""
        if hasattr(response.data, 'get') and 'results' in response.data:
            return response.data['results']  # Пагинированный ответ
        else:
            return response.data  # Обычный список

    def test_filter_by_country(self):
        """Тест фильтрации по стране"""
        response = self.client.get(
            reverse('networknode-list') + '?contact__country=Russia'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['name'], 'Russian Factory')

    def test_filter_by_node_type(self):
        """Тест фильтрации по типу узла"""
        response = self.client.get(
            reverse('networknode-list') + '?node_type=retail'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['name'], 'German Retail')

    def test_search_by_country(self):
        """Тест поиска по стране"""
        response = self.client.get(
            reverse('networknode-list') + '?search=Germany'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['name'], 'German Retail')

    def test_filter_by_city(self):
        """Тест фильтрации по городу"""
        response = self.client.get(
            reverse('networknode-list') + '?contact__city=Berlin'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['name'], 'German Retail')

    def test_multiple_filters(self):
        """Тест комбинированной фильтрации"""
        response = self.client.get(
            reverse('networknode-list') + '?contact__country=Germany&node_type=retail'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['name'], 'German Retail')

    def test_empty_filter_results(self):
        """Тест фильтрации с пустым результатом"""
        response = self.client.get(
            reverse('networknode-list') + '?contact__country=France'  # Несуществующая страна
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 0)
