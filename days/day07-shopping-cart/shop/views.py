from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Bike, Category

# The sort choices a visitor can pick from the dropdown
SORT_OPTIONS = {
    "newest": "-created_at",
    "price_low": "price",
    "price_high": "-price",
    "name": "name",
}


def shop_home(request):
    """The Shop page: one photo tile per category, now read from the database."""
    return render(request, "shop/shop_home.html", {"categories": Category.objects.all()})


def bike_list(request, slug=None):
    """
    ONE view for every category.

    The old project had kidsbike, womensbike, mensbike, sportsbike and
    accessories: five views and five templates with the same six cards
    typed by hand. Now the category comes from the URL.
    """
    bikes = Bike.objects.select_related("category")
    category = None

    if slug:
        category = get_object_or_404(Category, slug=slug)
        bikes = bikes.filter(category=category)

    query = request.GET.get("q", "").strip()
    if query:
        bikes = bikes.filter(Q(name__icontains=query) | Q(description__icontains=query))

    sort = request.GET.get("sort", "newest")
    bikes = bikes.order_by(SORT_OPTIONS.get(sort, "-created_at"))

    page = Paginator(bikes, 8).get_page(request.GET.get("page"))

    return render(request, "shop/bike_list.html", {
        "category": category,
        "categories": Category.objects.all(),
        "page": page,
        "query": query,
        "sort": sort,
    })


def bike_detail(request, slug):
    bike = get_object_or_404(Bike.objects.select_related("category"), slug=slug)
    related = Bike.objects.filter(category=bike.category).exclude(pk=bike.pk)[:3]
    return render(request, "shop/bike_detail.html", {"bike": bike, "related": related})
