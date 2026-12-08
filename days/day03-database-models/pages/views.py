from django.shortcuts import render

from shop.models import Bike


def home(request):
    """The BikeHub home page, now showing featured bikes from the database."""
    featured = Bike.objects.filter(is_featured=True).select_related("category")[:4]
    return render(request, "pages/home.html", {"featured": featured})


def about(request):
    return render(request, "pages/about.html")


def contact(request):
    return render(request, "pages/contact.html")
