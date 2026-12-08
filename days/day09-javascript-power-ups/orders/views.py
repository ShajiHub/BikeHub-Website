from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from cart.cart import Cart
from shop.models import Bike

from .forms import CheckoutForm
from .models import Order, OrderItem


@login_required
def checkout(request):
    cart = Cart(request)
    if not len(cart):
        messages.info(request, "Your cart is empty.")
        return redirect("shop:bike_list")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # transaction.atomic: either everything is saved, or nothing is
            with transaction.atomic():
                order = form.save(commit=False)
                order.user = request.user
                order.save()
                for line in cart:
                    bike = Bike.objects.select_for_update().get(pk=line["bike"].pk)
                    quantity = min(line["quantity"], bike.stock)
                    if quantity == 0:
                        continue
                    OrderItem.objects.create(order=order, bike=bike, price=bike.price, quantity=quantity)
                    bike.stock -= quantity
                    bike.save(update_fields=["stock"])
            cart.clear()
            return redirect("orders:success", order_id=order.id)
    else:
        # Fill in what we already know about the user
        form = CheckoutForm(initial={
            "full_name": request.user.get_full_name(),
            "email": request.user.email,
        })

    return render(request, "orders/checkout.html", {"form": form, "cart": cart})


@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, "orders/success.html", {"order": order})


@login_required
def order_detail(request, order_id):
    # user=request.user makes sure people can only see their own orders
    order = get_object_or_404(Order.objects.prefetch_related("items__bike"), id=order_id, user=request.user)
    return render(request, "orders/detail.html", {"order": order})
