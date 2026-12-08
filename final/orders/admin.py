from django.contrib import admin

from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    """Show the order lines inside the order page in the admin."""
    model = OrderItem
    extra = 0
    readonly_fields = ["bike", "price", "quantity"]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "full_name", "user", "status", "created_at"]
    list_filter = ["status", "created_at"]
    list_editable = ["status"]
    search_fields = ["full_name", "email", "user__username"]
    inlines = [OrderItemInline]
