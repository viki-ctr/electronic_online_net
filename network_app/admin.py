from django.contrib import admin
from django.utils.html import format_html

from .models import Contact, NetworkNode, Product


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ["email", "country", "city", "street", "house_number"]
    list_filter = ["country", "city"]


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "model", "release_date"]
    list_filter = ["release_date"]


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ["name", "node_type", "level", "supplier_link", "debt", "created_at"]
    list_filter = ["node_type", "contact__city", "level"]
    actions = ["clear_debt"]

    def supplier_link(self, obj):
        if obj.supplier:
            return format_html(
                '<a href="/admin/network/networknode/{}/change/">{}</a>', obj.supplier.id, obj.supplier.name
            )
        return "Нет поставщика"

    supplier_link.short_description = "Поставщик"

    def clear_debt(self, request, queryset):
        updated = queryset.update(debt=0.00)
        self.message_user(request, f"Задолженность очищена для {updated} объектов")

    clear_debt.short_description = "Очистить задолженность перед поставщиком"
