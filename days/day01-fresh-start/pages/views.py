from django.shortcuts import render


def home(request):
    """The BikeHub home page."""
    return render(request, "pages/home.html")
