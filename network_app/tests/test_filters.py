from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase

from network_app.models import Contact, NetworkNode


class FilterTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="testuser", password="testpass123", is_active=True)
        self.client.force_authenticate(user=self.user)

        contact1 = Contact.objects.create(
            email="russia@example.com", country="Russia", city="Moscow", street="Lenina", house_number="1"
        )

        contact2 = Contact.objects.create(
            email="germany@example.com", country="Germany", city="Berlin", street="Haupt", house_number="10"
        )

        contact3 = Contact.objects.create(
            email="usa@example.com", country="USA", city="New York", street="Broadway", house_number="100"
        )

        self.node1 = NetworkNode.objects.create(name="Russian Factory", node_type="factory", contact=contact1)

        self.node2 = NetworkNode.objects.create(name="German Retail", node_type="retail", contact=contact2)

        self.node3 = NetworkNode.objects.create(name="USA Entrepreneur", node_type="entrepreneur", contact=contact3)

    def get_response_data(self, response):
        if hasattr(response.data, "get") and "results" in response.data:
            return response.data["results"]
        else:
            return response.data

    def test_filter_by_country(self):
        response = self.client.get(reverse("networknode-list") + "?contact__country=Russia")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["name"], "Russian Factory")

    def test_filter_by_node_type(self):
        response = self.client.get(reverse("networknode-list") + "?node_type=retail")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["name"], "German Retail")

    def test_search_by_country(self):
        response = self.client.get(reverse("networknode-list") + "?search=Germany")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["name"], "German Retail")

    def test_filter_by_city(self):
        response = self.client.get(reverse("networknode-list") + "?contact__city=Berlin")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["name"], "German Retail")

    def test_multiple_filters(self):
        response = self.client.get(reverse("networknode-list") + "?contact__country=Germany&node_type=retail")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["name"], "German Retail")

    def test_empty_filter_results(self):
        response = self.client.get(reverse("networknode-list") + "?contact__country=France")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = self.get_response_data(response)
        self.assertEqual(len(data), 0)
