# Day 4: Shop catalog

**Goal:** replace our five copy-paste category pages with **one** view and **one** template that work for every category, plus search, sorting, pages of results and a page for each bike.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `shop/views.py` | Changed | `shop_home`, `bike_list`, `bike_detail` |
| `shop/urls.py` | New | The shop's addresses |
| `shop/models.py` | Changed | `get_absolute_url` on Category and Bike |
| `shop/templates/shop/shop_home.html` | New | The category tiles (our old Shop page) |
| `shop/templates/shop/bike_list.html` | New | One list page for all categories |
| `shop/templates/shop/bike_detail.html` | New | One bike |
| `bikeWebsiteProj/urls.py` | Changed | `shop/` goes to the shop app |
| `bw/views.py`, `bw/urls.py` | Changed | `shop`, `kidsbike`, `womensbike`, `mensbike`, `sportsbike`, `accessories` removed |
| `bw/templates/pages/` | Changed | The 5 category pages and `shop.html` deleted |

## Step by step

### 1. Before and after

Before: 5 views + 5 templates, each with six hand-typed cards that all said "$300.99". Adding one bike meant editing HTML.

After:

```python
# shop/urls.py
app_name = "shop"

urlpatterns = [
    path("", views.shop_home, name="home"),
    path("all/", views.bike_list, name="bike_list"),
    path("category/<slug:slug>/", views.bike_list, name="category"),
    path("bike/<slug:slug>/", views.bike_detail, name="bike_detail"),
]
```

`<slug:slug>` grabs part of the address and hands it to the view. `/shop/category/kids/` gives `slug="kids"`.

`app_name = "shop"` means links are written `{% url 'shop:category' 'kids' %}`. No clash with other apps.

### 2. One view for every category

```python
def bike_list(request, slug=None):
    bikes = Bike.objects.select_related("category")
    category = None

    if slug:
        category = get_object_or_404(Category, slug=slug)
        bikes = bikes.filter(category=category)
```

`get_object_or_404`: if someone types `/shop/category/unicorns/`, they get a "not found" page, not a crash.

### 3. Search

```python
query = request.GET.get("q", "").strip()
if query:
    bikes = bikes.filter(Q(name__icontains=query) | Q(description__icontains=query))
```

`Q(...) | Q(...)` means "name contains it **or** description contains it". `icontains` ignores upper and lower case.

### 4. Sort

```python
SORT_OPTIONS = {
    "newest": "-created_at",
    "price_low": "price",
    "price_high": "-price",
    "name": "name",
}
sort = request.GET.get("sort", "newest")
bikes = bikes.order_by(SORT_OPTIONS.get(sort, "-created_at"))
```

We never pass the user's text straight into `order_by`. We look it up in our own list, so only the four allowed choices work.

### 5. Pages of results

```python
page = Paginator(bikes, 8).get_page(request.GET.get("page"))
```

8 bikes per page. `get_page` copes with `?page=abc` or `?page=999` by itself.

### 6. A link for every object

```python
def get_absolute_url(self):
    return reverse("shop:bike_detail", args=[self.slug])
```

In any template: `<a href="{{ bike.get_absolute_url }}">`. If the URL ever changes, it changes in one place.

### 7. The search and sort form

A `GET` form, because searching does not change any data, and the result can be bookmarked:

```html
<form class="toolbar" method="get">
  <input type="search" name="q" value="{{ query }}" placeholder="Search bikes...">
  <select name="sort">
    <option value="newest">Newest</option>
    <option value="price_low">Price: low to high</option>
    ...
  </select>
  <button class="btn btn-red btn-small" type="submit">Apply</button>
</form>
```

## Try it

- http://127.0.0.1:8000/shop/ shows the 5 photo tiles.
- Click **Kids**: only kids bikes.
- Search "trail", then sort by price.
- Add a bike in the admin and it appears straight away.

**Next:** Day 5, a contact form that really works.
