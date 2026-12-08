# Day 8: Checkout and orders

**Goal:** turn a cart into a saved order. Logged-in users fill in a delivery form, we save the order and its lines, take the bikes out of stock, empty the cart, and show a thank-you page. Orders also appear on the profile page.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `orders/` | New app | Orders |
| `orders/models.py` | New | `Order` and `OrderItem` |
| `orders/forms.py` | New | `CheckoutForm` |
| `orders/views.py` | New | checkout, thank-you, order detail |
| `orders/urls.py` | New | `/orders/checkout/`, `/orders/5/` ... |
| `orders/admin.py` | New | See and update orders |
| `orders/templates/orders/*.html` | New | checkout, success, detail |
| `cart/templates/cart/detail.html` | Changed | "Checkout" button |
| `accounts/views.py`, `profile.html` | Changed | "My orders" list |
| `bw/static/css/style.css` | Changed | Order styles and status colours |

## Step by step

### 1. Two models

```python
class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PAID = "paid", "Paid"
        SHIPPED = "shipped", "Shipped"
        DELIVERED = "delivered", "Delivered"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="orders")
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    address = models.CharField(max_length=250)
    city = models.CharField(max_length=100)
    postcode = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    bike = models.ForeignKey(Bike, on_delete=models.PROTECT)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)
```

One order has many items. Why copy the **price** into `OrderItem`? If we change a bike's price next month, old orders must still show what the customer actually paid.

`TextChoices` gives us a dropdown in the admin and safe values in the database.

### 2. The checkout form

```python
class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["full_name", "email", "address", "city", "postcode"]
```

### 3. The checkout view

```python
@login_required
def checkout(request):
    cart = Cart(request)
    if not len(cart):
        return redirect("shop:bike_list")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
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
        form = CheckoutForm(initial={
            "full_name": request.user.get_full_name(),
            "email": request.user.email,
        })
    return render(request, "orders/checkout.html", {"form": form, "cart": cart})
```

The new ideas:

- **`commit=False`** builds the order without saving, so we can set `order.user` first.
- **`transaction.atomic()`**: everything inside is saved together, or nothing is. If the power cuts out halfway, we never get an order with half its bikes.
- **`select_for_update()`** locks that bike row for a moment, so two people buying the last bike at the same second cannot both get it.
- **`initial=`** fills in the name and email we already know.

### 4. Only your own orders

```python
order = get_object_or_404(Order, id=order_id, user=request.user)
```

Without `user=request.user`, anyone could type `/orders/1/`, `/orders/2/`... and read other people's addresses.

### 5. Orders on the profile

```python
orders = request.user.orders.prefetch_related("items")
```

The profile lists each order with its date, total and a coloured status label (`.status-pending`, `.status-shipped`...).

## Try it

1. Add bikes, open the cart, press **Checkout**.
2. Not logged in? You are asked to log in first, then sent back.
3. Place the order: the thank-you page shows the order number.
4. Open the bike again: the stock went down. Open your profile: the order is there.
5. In the admin, change the status to "Shipped" and refresh the profile.

**Next:** Day 9, JavaScript power-ups.
