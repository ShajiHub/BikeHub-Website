from django.contrib import messages
from django.shortcuts import redirect, render

from shop.models import Bike

from .forms import ContactForm


def home(request):
    """The BikeHub home page, showing featured bikes from the database."""
    featured = Bike.objects.filter(is_featured=True).select_related("category")[:4]
    return render(request, "pages/home.html", {"featured": featured})


def gallery(request):
    """A photo wall of our bikes. JavaScript turns it into a lightbox."""
    bikes = Bike.objects.select_related("category")
    return render(request, "pages/gallery.html", {"bikes": bikes})


def about(request):
    return render(request, "pages/about.html")


def contact(request):
    """
    GET  -> show an empty form
    POST -> check the form; if it is valid save it and redirect,
            if not, show the form again with error messages
    """
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks! Your message has been sent. We will reply soon.")
            return redirect("pages:contact")
    else:
        form = ContactForm()

    return render(request, "pages/contact.html", {"form": form})
