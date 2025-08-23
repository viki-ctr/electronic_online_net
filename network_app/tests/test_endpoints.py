from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.contrib.auth.models import User

from network_app.models import Contact, Product, NetworkNode


class APITests(APITestCase):
    def setUp(self):
        self.client = APIClient()

        # Создаем активного и неактивного пользователей
        self.active_user = User.objects.create_user(
            username='activeuser',
            password='testpass123',
            is_active=True
        )

        self.inactive_user = User.objects.create_user(
            username='inactiveuser',
            password='testpass123',
            is_active=False
        )

        # Создаем тестовые данные
        self.contact = Contact.objects.create(
            email='test@example.com',
            country='Russia',
            city='Moscow',
            street='Test',
            house_number='123'
        )

        self.product = Product.objects.create(
            name='Test Product',
            model='Test Model',
            release_date='2023-01-01'
        )

        self.network_node = NetworkNode.objects.create(
            name='Test Node',
            node_type='factory',
            contact=self.contact
        )
        self.network_node.products.add(self.product)

    def test_api_access_for_active_user(self):
        """Тест доступа к API для активного пользователя"""
        self.client.force_authenticate(user=self.active_user)

        response = self.client.get(reverse('networknode-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_api_access_denied_for_inactive_user(self):
        """Тест запрета доступа к API для неактивного пользователя"""
        self.client.force_authenticate(user=self.inactive_user)

        response = self.client.get(reverse('networknode-list'))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_api_access_denied_for_anonymous(self):
        """Тест запрета доступа к API для анонимного пользователя"""
        response = self.client.get(reverse('networknode-list'))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_network_nodes_list(self):
        """Тест получения списка узлов сети"""
        self.client.force_authenticate(user=self.active_user)

        response = self.client.get(reverse('networknode-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        if hasattr(response.data, 'get'):
            # Если response.data - словарь (скорее всего с пагинацией)
            if 'results' in response.data:
                data_length = len(response.data['results'])
            elif 'count' in response.data:
                data_length = response.data['count']
            else:
                data_length = len(response.data)
        else:
            # Если response.data - список
            data_length = len(response.data)

        self.assertEqual(data_length, 1)


    def test_network_node_detail(self):
        """Тест получения детальной информации об узле сети"""
        self.client.force_authenticate(user=self.active_user)

        response = self.client.get(reverse('networknode-detail', args=[self.network_node.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Test Node')

    def test_create_network_node(self):
        """Тест создания нового узла сети"""
        self.client.force_authenticate(user=self.active_user)

        # Создаем новый контакт для теста
        new_contact = Contact.objects.create(
            email='new@example.com',
            country='Germany',
            city='Berlin',
            street='Haupt',
            house_number='10'
        )

        data = {
            'name': 'New Factory',
            'node_type': 'factory',
            'contact': new_contact.id,
            'products': [self.product.id]
        }

        response = self.client.post(reverse('networknode-list'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(NetworkNode.objects.count(), 2)

    def test_update_network_node(self):
        """Тест обновления узла сети"""
        self.client.force_authenticate(user=self.active_user)

        data = {'name': 'Updated Node Name'}
        response = self.client.patch(
            reverse('networknode-detail', args=[self.network_node.id]),
            data
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.network_node.refresh_from_db()
        self.assertEqual(self.network_node.name, 'Updated Node Name')

    def test_delete_network_node(self):
        """Тест удаления узла сети"""
        self.client.force_authenticate(user=self.active_user)

        response = self.client.delete(
            reverse('networknode-detail', args=[self.network_node.id])
        )

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(NetworkNode.objects.count(), 0)
