from django.urls import path

from . import views

app_name = "shop"

urlpatterns = [
    path("", views.shop_home, name="home"),
    path("all/", views.bike_list, name="bike_list"),
    path("category/<slug:slug>/", views.bike_list, name="category"),
    path("bike/<slug:slug>/", views.bike_detail, name="bike_detail"),
]
