from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import contactForm
from shop.models import Bike

# Day 1 clean-up:
# * removed imports we never used (urllib, HttpResponse, matplotlib,
#   serializers, json). matplotlib was not even installed on most computers.
# * removed the first of two "logout" functions (the second one replaced it anyway)
# * every view now ALWAYS returns a page. Before, a form with a mistake
#   returned nothing and Django showed an error screen.


def home(request):
    """Day 3: the home page now shows featured bikes from the database."""
    featured = Bike.objects.filter(is_featured=True).select_related("category")[:4]
    return render(request, "pages/home.html", {"featured": featured})


def about(request):
    return render(request, "pages/about.html")


def contact(request):
    """
    Day 5: GET shows an empty form. POST checks it:
    valid -> save, add a thank-you message, then REDIRECT;
    not valid -> show the form again with the errors.
    """
    if request.method == "POST":
        cform = contactForm(request.POST)
        if cform.is_valid():
            cform.save()
            messages.success(request, "Thanks! Your message has been sent. We will reply soon.")
            return redirect("contact")
    else:
        cform = contactForm()
    return render(request, "pages/contact.html", {"contactForm": cform})


def gallery(request):
    return render(request, "pages/gallery.html")


def cart(request):
    return render(request, "pages/cart.html")
