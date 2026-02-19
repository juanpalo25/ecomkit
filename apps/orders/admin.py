from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "unit_price", "quantity", "line_total")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer_name", "customer_email", "total", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("customer_name", "customer_email")
    inlines = [OrderItemInline]
    readonly_fields = ("total", "created_at")