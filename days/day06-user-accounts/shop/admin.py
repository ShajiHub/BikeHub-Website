from django.contrib import admin

from .models import Bike, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    prepopulated_fields = {"slug": ["name"]}


@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "price", "stock", "is_featured"]
    list_filter = ["category", "is_featured"]
    list_editable = ["price", "stock", "is_featured"]
    search_fields = ["name", "description"]
    prepopulated_fields = {"slug": ["name"]}
