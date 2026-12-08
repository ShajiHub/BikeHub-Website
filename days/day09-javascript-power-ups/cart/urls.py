from django.urls import path

from . import views

app_name = "cart"

urlpatterns = [
    path("", views.cart_detail, name="detail"),
    path("add/<int:bike_id>/", views.cart_add, name="add"),
    path("update/<int:bike_id>/", views.cart_update, name="update"),
    path("remove/<int:bike_id>/", views.cart_remove, name="remove"),
]
