"""
A shopping cart that lives in the visitor's session.

The session is like a small private notebook Django keeps for each
browser. We store the cart in it as a dictionary:

    {"3": 1, "7": 2}   ->  bike id 3 x1, bike id 7 x2

No database table is needed and it works for guests too.
"""
from decimal import Decimal

from shop.models import Bike

CART_SESSION_KEY = "cart"


class Cart:
    def __init__(self, request):
        self.session = request.session
        self.items = self.session.setdefault(CART_SESSION_KEY, {})

    def add(self, bike, quantity=1, replace=False):
        key = str(bike.id)  # session data must use text keys
        current = 0 if replace else self.items.get(key, 0)
        # Never put more in the cart than we have in stock
        self.items[key] = max(0, min(current + quantity, bike.stock))
        if self.items[key] == 0:
            del self.items[key]
        self.save()

    def remove(self, bike):
        self.items.pop(str(bike.id), None)
        self.save()

    def clear(self):
        self.session[CART_SESSION_KEY] = {}
        self.items = self.session[CART_SESSION_KEY]
        self.save()

    def save(self):
        self.session.modified = True  # tell Django the session changed

    def __iter__(self):
        """Loop over the cart and get bikes with line totals."""
        bikes = Bike.objects.filter(id__in=self.items.keys()).select_related("category")
        for bike in bikes:
            quantity = self.items[str(bike.id)]
            yield {
                "bike": bike,
                "quantity": quantity,
                "line_total": bike.price * quantity,
            }

    def __len__(self):
        """Total number of items, used for the navbar badge."""
        return sum(self.items.values())

    @property
    def total(self):
        return sum((line["line_total"] for line in self), Decimal("0.00"))
