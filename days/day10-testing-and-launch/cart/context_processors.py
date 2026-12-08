from .cart import Cart


def cart(request):
    """Puts the number of items in the cart into every template."""
    return {"cart_count": len(Cart(request))}
