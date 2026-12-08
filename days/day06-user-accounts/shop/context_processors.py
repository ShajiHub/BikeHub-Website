from .models import Category


def categories(request):
    """Makes the category list available in every template (for the navbar)."""
    return {"nav_categories": Category.objects.all()}
