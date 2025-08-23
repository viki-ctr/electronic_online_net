from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import render
from django.views.generic import TemplateView
from .models import NetworkNode, Contact, Product
from .serializers import (
    NetworkNodeSerializer,
    NetworkNodeCreateSerializer,
    ContactSerializer,
    ProductSerializer
)
from .filters import NetworkNodeFilter


class HomeView(TemplateView):
    template_name = 'api_home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Электронная торговая сеть - API'
        return context


class IsActiveUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_active


class NetworkNodeViewSet(viewsets.ModelViewSet):
    permission_classes = [IsActiveUser]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = NetworkNodeFilter
    search_fields = ['contact__country']
    queryset = NetworkNode.objects.all()

    def get_queryset(self):
        return NetworkNode.objects.select_related('contact', 'supplier').prefetch_related('products')

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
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
