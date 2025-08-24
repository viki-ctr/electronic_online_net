from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from network_app.models import Contact, NetworkNode, Product


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()

        self.active_user = User.objects.create_user(
            username="activeuser", password="testpass123", email="active@example.com", is_active=True
        )

        refresh = RefreshToken.for_user(self.active_user)
        self.access_token = str(refresh.access_token)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.access_token}")

        self.contact = Contact.objects.create(
            email="test@example.com", country="Russia", city="Moscow", street="Test", house_number="123"
        )

        self.product = Product.objects.create(name="Test Product", model="Test Model", release_date="2023-01-01")

        self.network_node = NetworkNode.objects.create(name="Test Node", node_type="factory", contact=self.contact)
        self.network_node.products.add(self.product)

    def test_home_view(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTemplateUsed(response, "api_home.html")
        self.assertIn("title", response.context_data)

    def test_network_node_list(self):
        response = self.client.get(reverse("networknode-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("results", response.data)

    def test_contact_list(self):
        response = self.client.get(reverse("contact-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("results", response.data)

    def test_product_list(self):
        response = self.client.get(reverse("product-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("results", response.data)

    def test_user_profile_view(self):
        response = self.client.get(reverse("profile"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], "activeuser")

    def test_user_profile_view_unauthenticated(self):
        self.client.credentials()
        response = self.client.get(reverse("profile"))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
