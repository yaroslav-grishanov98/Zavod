from django.contrib import admin
from django.utils.html import format_html
from .models import NetworkNode, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'model', 'release_date']
    list_filter = ['release_date']
    search_fields = ['name', 'model']


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ['name', 'node_type_display', 'email', 'city', 'supplier_link', 'debt', 'created_at']
    list_filter = ['city', 'country', 'node_type']
    search_fields = ['name', 'email', 'city']
    actions = ['clear_debt']

    def node_type_display(self, obj):
        return obj.get_node_type_display()

    node_type_display.short_description = 'Тип звена'

    def supplier_link(self, obj):
        if obj.supplier:
            return format_html('<a href="/admin/network/networknode/{}/change/">{}</a>',
                               obj.supplier.id, obj.supplier.name)
        return "Нет поставщика"

    supplier_link.short_description = 'Поставщик'
    supplier_link.allow_tags = True

    def clear_debt(self, request, queryset):
        updated = queryset.update(debt=0)
        self.message_user(request, f"Задолженность очищена для {updated} объектов")

    clear_debt.short_description = "Очистить задолженность перед поставщиком"
    