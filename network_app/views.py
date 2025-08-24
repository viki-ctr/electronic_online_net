from django.contrib.auth.models import User
from django.views.generic import TemplateView
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics, permissions, viewsets

from .filters import NetworkNodeFilter
from .models import Contact, NetworkNode, Product
from .serializers import (ContactSerializer, NetworkNodeCreateSerializer, NetworkNodeSerializer, ProductSerializer,
                          UserSerializer)


class HomeView(TemplateView):
    template_name = "api_home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Электронная торговая сеть - API"
        return context


class IsActiveUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_active


class NetworkNodeViewSet(viewsets.ModelViewSet):
    permission_classes = [IsActiveUser]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = NetworkNodeFilter
    search_fields = ["contact__country"]
    queryset = NetworkNode.objects.all().order_by("-created_at")

    def get_queryset(self):
        return NetworkNode.objects.select_related("contact", "supplier").prefetch_related("products")

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return NetworkNodeCreateSerializer
        return NetworkNodeSerializer


class ContactViewSet(viewsets.ModelViewSet):
    permission_classes = [IsActiveUser]
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer


class ProductViewSet(viewsets.ModelViewSet):
    permission_classes = [IsActiveUser]
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        user = serializer.save()
        user.set_password(self.request.data.get("password"))
        user.save()


class UserProfileView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
