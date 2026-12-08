# Day 8: Checkout and orders

**Goal:** turn the cart into a real order saved in the database, lower the stock, empty the cart, and show each customer their order history.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `orders/` | New app | Orders |
| `orders/models.py` | New | `Order` and `OrderItem` |
| `orders/forms.py` | New | `CheckoutForm` (delivery details) |
| `orders/views.py` | New | `checkout`, `order_success`, `order_detail` |
| `orders/urls.py` | New | Three order URLs |
| `orders/admin.py` | New | Orders with their items inside |
| `orders/migrations/0001_initial.py` | New | Made by Django |
| `accounts/views.py` | Changed | Profile now sends the user's orders |
| `templates/accounts/profile.html` | Changed | "My orders" list |
| `templates/cart/detail.html` | Changed | "Checkout" button |
| `templates/orders/*.html` | New | Checkout, thank you and order pages |
| `static/css/style.css` | Changed | Summary and status badge styles |

## Step by step

### 1. Two models: the order and its lines

```python
class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PAID = "paid", "Paid"
        SHIPPED = "shipped", "Shipped"
        DELIVERED = "delivered", "Delivered"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="orders")
    full_name = models.CharField(max_length=120)
    ...
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    bike = models.ForeignKey(Bike, on_delete=models.PROTECT)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)
```

* One order has many items. `related_name="items"` lets us write `order.items.all()`.
* `TextChoices` gives a fixed list of statuses, shown as a dropdown in the admin.
* **We copy the price into OrderItem.** If the bike costs more next month, old orders still show what the customer really paid.

### 2. The checkout view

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
                    OrderItem.objects.create(order=order, bike=bike, price=bike.price, quantity=quantity)
                    bike.stock -= quantity
                    bike.save(update_fields=["stock"])
            cart.clear()
            return redirect("orders:success", order_id=order.id)
```

The key ideas, in plain words:

* **`commit=False`**: "build the order, but wait, I still need to add the user before saving".
* **`transaction.atomic()`**: all or nothing. If anything fails halfway, the database rolls back as if nothing happened. No half orders.
* **`select_for_update()`**: lock this bike row while we change its stock, so two people buying the last bike at the same moment cannot both get it.
* We check the stock again here, because it may have changed since the item went into the cart.

### 3. Filling in what we already know

```python
form = CheckoutForm(initial={
    "full_name": request.user.get_full_name(),
    "email": request.user.email,
})
```

Small touch: name and email are already filled in.

### 4. People can only see their own orders

```python
order = get_object_or_404(Order, id=order_id, user=request.user)
```

Adding `user=request.user` is the security check. If you change the number in the address bar to someone else's order, you get a 404.

### 5. Order history on the profile

```python
orders = request.user.orders.prefetch_related("items")
```

`prefetch_related` loads all the items in one extra query instead of one query per order.

### 6. Admin with inlines

```python
class OrderItemInline(admin.TabularInline):
    model = OrderItem

class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInline]
    list_editable = ["status"]
```

Staff open an order and see its bikes right inside it, and can change the status from the list.

## Try it yourself

* Add two bikes, check out, and look at the stock in the admin before and after.
* Change an order to "Shipped" in the admin and look at your profile.
* Log in as another user and try to open the first user's order URL.

## Recap

Orders, order items, transactions, row locking, and private order history. BikeHub now works end to end.

**Next time:** JavaScript makes it feel fast and modern.
