# Day 7: Shopping cart

**Goal:** our Cart page was a picture. Today it becomes a real cart: add bikes, change quantities, remove them, see the total, and a little counter in the navbar.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `cart/` | New app | Everything about the cart |
| `cart/cart.py` | New | The `Cart` class that stores the cart in the session |
| `cart/views.py` | New | detail, add, update, remove |
| `cart/urls.py` | New | `/cart/`, `/cart/add/3/` ... |
| `cart/context_processors.py` | New | Puts `cart_count` on every page |
| `cart/templates/cart/detail.html` | New | The cart page |
| `bikeWebsiteProj/settings.py`, `urls.py` | Changed | Turn the app on |
| `bw/templates/partials/_bike_card.html` | Changed | "Add to cart" button |
| `shop/templates/shop/bike_detail.html` | Changed | Quantity and "Add to cart" |
| `bw/templates/partials/_navbar.html` | Changed | Cart badge |
| `bw/templates/pages/cart.html`, `bw/views.py` | Removed / changed | The old placeholder is gone |

## Step by step

### 1. Where does the cart live?

In the **session**: a small private notebook Django keeps for each browser. We store a dictionary of bike id to quantity:

```python
{"3": 1, "7": 2}   # bike 3 x1, bike 7 x2
```

No table needed, and it works for visitors who have not logged in.

### 2. The Cart class

```python
class Cart:
    def __init__(self, request):
        self.session = request.session
        self.items = self.session.setdefault("cart", {})

    def add(self, bike, quantity=1, replace=False):
        key = str(bike.id)
        current = 0 if replace else self.items.get(key, 0)
        self.items[key] = max(0, min(current + quantity, bike.stock))
        if self.items[key] == 0:
            del self.items[key]
        self.save()

    def save(self):
        self.session.modified = True
```

- Keys are text (`"3"`) because the session is saved as JSON.
- `min(..., bike.stock)`: you cannot add 10 bikes when we have 2.
- `session.modified = True` tells Django to save the change.

Looping over the cart gives each bike with its line total:

```python
def __iter__(self):
    bikes = Bike.objects.filter(id__in=self.items.keys())
    for bike in bikes:
        quantity = self.items[str(bike.id)]
        yield {"bike": bike, "quantity": quantity, "line_total": bike.price * quantity}
```

### 3. Views that change data use POST

```python
@require_POST
def cart_add(request, bike_id):
    bike = get_object_or_404(Bike, id=bike_id)
    cart = Cart(request)
    if not bike.in_stock:
        messages.error(request, f"Sorry, {bike.name} is out of stock.")
    else:
        cart.add(bike, get_quantity(request))
        messages.success(request, f"{bike.name} was added to your cart.")
    return redirect(safe_next(request))
```

Two small helpers keep it safe:

- `get_quantity` turns bad input like `"abc"` or `-5` into `1`.
- `safe_next` sends you back to the page you came from, but only if that page is on **our** site.

### 4. The button on every card

```html
<form action="{% url 'cart:add' bike.id %}" method="post">
  {% csrf_token %}
  <input type="hidden" name="next" value="{{ request.get_full_path }}">
  <button type="submit">Add to Cart</button>
</form>
```

### 5. A counter on every page

A **context processor** is a function whose result is added to every template:

```python
def cart(request):
    return {"cart_count": len(Cart(request))}
```

Register it in `settings.py` under `TEMPLATES` > `OPTIONS` > `context_processors`, then in the navbar:

```html
<a href="{% url 'cart:detail' %}">Cart <span class="badge">{{ cart_count }}</span></a>
```

### 6. The cart page

A table with a quantity box and an Update button on each line, a Remove button, and the total. An empty cart shows a friendly "Still thinking?" and a link back to the shop.

## Try it

1. Add two bikes from the shop. The badge counts up.
2. Open the cart, change a quantity to 99 and press Update: it stops at the stock.
3. Remove one. Close the tab, come back: the cart is still there.

**Next:** Day 8, checkout and orders.
