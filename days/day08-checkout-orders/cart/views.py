from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from shop.models import Bike

from .cart import Cart


def get_quantity(request):
    """Read the quantity from the form safely (bad input becomes 1)."""
    try:
        return max(1, int(request.POST.get("quantity", 1)))
    except ValueError:
        return 1


def safe_next(request):
    """Only follow 'next' if it points back to our own site."""
    next_url = request.POST.get("next")
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return next_url
    return "cart:detail"


def cart_detail(request):
    return render(request, "cart/detail.html", {"cart": Cart(request)})


@require_POST
def cart_add(request, bike_id):
    """Add a bike to the cart. Only POST is allowed because it changes data."""
    bike = get_object_or_404(Bike, id=bike_id)
    quantity = get_quantity(request)
    cart = Cart(request)

    if not bike.in_stock:
        messages.error(request, f"Sorry, {bike.name} is out of stock.")
    else:
        cart.add(bike, quantity)
        messages.success(request, f"{bike.name} was added to your cart.")

    return redirect(safe_next(request))


@require_POST
def cart_update(request, bike_id):
    bike = get_object_or_404(Bike, id=bike_id)
    quantity = get_quantity(request)
    Cart(request).add(bike, quantity, replace=True)
    return redirect("cart:detail")


@require_POST
def cart_remove(request, bike_id):
    bike = get_object_or_404(Bike, id=bike_id)
    Cart(request).remove(bike)
    messages.info(request, f"{bike.name} was removed from your cart.")
    return redirect("cart:detail")
