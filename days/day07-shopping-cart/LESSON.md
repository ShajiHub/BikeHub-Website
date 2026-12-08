# Day 7: The shopping cart

**Goal:** let anyone (logged in or not) add bikes to a cart, change how many they want, remove items, and see the total.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `cart/` | New app | The cart |
| `cart/cart.py` | New | A `Cart` class that keeps items in the session |
| `cart/views.py` | New | View, add, update and remove |
| `cart/urls.py` | New | The four cart URLs |
| `cart/context_processors.py` | New | Puts the item count in every page |
| `bikehub/settings.py`, `bikehub/urls.py` | Changed | App, URLs and context processor added |
| `templates/cart/detail.html` | New | The cart page |
| `templates/shop/bike_detail.html` | Changed | Quantity box and "Add to cart" |
| `templates/partials/_bike_card.html` | Changed | "Add to cart" button on every card |
| `templates/partials/_navbar.html` | Changed | Cart link with a count badge |
| `static/css/style.css` | Changed | Badge, table and summary styles |

## The idea: the session

The session is a small private notebook Django keeps for each browser. It survives page changes, and it works for guests, so no login is needed to shop.

We keep the cart in it as a dictionary of bike id to quantity:

```python
{"3": 1, "7": 2}    # bike 3 x1, bike 7 x2
```

No new database table, and no migration today.

## Step by step

### 1. A Cart class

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
```

* `setdefault("cart", {})`: give me the cart, or make an empty one.
* `str(bike.id)`: session keys must be text.
* `min(..., bike.stock)`: you can never put more in the cart than we have.
* `replace=True` is for the "Update" button: set the number, do not add to it.

Wrapping the logic in a class keeps the views tiny and lets us reuse it on Day 8.

### 2. Making the class easy to loop over

```python
def __iter__(self):
    bikes = Bike.objects.filter(id__in=self.items.keys())
    for bike in bikes:
        quantity = self.items[str(bike.id)]
        yield {"bike": bike, "quantity": quantity, "line_total": bike.price * quantity}

def __len__(self):
    return sum(self.items.values())
```

Because of `__iter__` we can write `{% for line in cart %}` in a template. Because of `__len__` we can write `len(cart)` to get the number of items.

### 3. Views that change data only accept POST

```python
@require_POST
def cart_add(request, bike_id):
    bike = get_object_or_404(Bike, id=bike_id)
    quantity = get_quantity(request)
    ...
```

Anything that changes data should be a POST, never a plain link. Search engines and browser previews follow links, and we do not want them filling carts.

`get_quantity` turns bad input (like "abc") into 1 instead of crashing.

### 4. Going back where you came from, safely

The "Add to cart" form sends a hidden `next` field with the current page. We only follow it if it points to our own site:

```python
if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
    return next_url
```

Without this check, a trick link could send your visitors to another website.

### 5. The badge in the navbar

```python
def cart(request):
    return {"cart_count": len(Cart(request))}
```

Same trick as the category list on Day 4: a context processor puts `cart_count` on every page.

### 6. The cart page

A table with one row per bike, an Update form and a Remove form per row, and the total at the bottom:

```html
<p>Total: <span class="price big">£{{ cart.total }}</span></p>
```

## Try it yourself

* Add the same bike twice, then look at the quantity.
* Try to set the quantity higher than the stock. It stops at the stock number.
* Open the site in a private window. That window has its own, empty cart.

## Recap

A full cart with no database table, using the session, a small class, POST-only views and a safe redirect.

**Next time:** checkout. Turn the cart into a saved order and reduce the stock.
