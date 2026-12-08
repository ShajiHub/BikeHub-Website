from django.urls import path

from . import views

# Day 1: the app now owns its own URLs (they used to live in bikeWebsiteProj/urls.py).
# Every path ends with "/" and the duplicate "logout" line is gone.
# Day 6: login, logout, signup and profile moved to the accounts app.
urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("gallery/", views.gallery, name="gallery"),
    path("cart/", views.cart, name="cart"),
]
