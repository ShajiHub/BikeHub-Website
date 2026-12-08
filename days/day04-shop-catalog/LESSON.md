# Day 4: The shop catalog

**Goal:** build the shop: a page for all bikes, a page for each category, search, sorting, page numbers, and a detail page for every bike.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `shop/urls.py` | New | Three shop URLs |
| `shop/views.py` | New | `bike_list` and `bike_detail` |
| `shop/context_processors.py` | New | Sends the category list to every page |
| `shop/models.py` | Changed | `get_absolute_url()` on Category and Bike |
| `bikehub/urls.py` | Changed | `shop/` added |
| `bikehub/settings.py` | Changed | Context processor registered |
| `templates/shop/bike_list.html` | New | Shop page with filters |
| `templates/shop/bike_detail.html` | New | One bike |
| `templates/partials/_navbar.html` | Changed | "Shop" dropdown with categories |
| `templates/partials/_bike_card.html` | Changed | Cards now link to the bike |
| `static/css/style.css` | Changed | Dropdown, filters, detail page |

## Step by step

### 1. Three URLs, two views

```python
app_name = "shop"
urlpatterns = [
    path("", views.bike_list, name="bike_list"),
    path("category/<slug:slug>/", views.bike_list, name="category"),
    path("bike/<slug:slug>/", views.bike_detail, name="bike_detail"),
]
```

`<slug:slug>` is a placeholder. For `/shop/category/kids/` Django calls `bike_list(request, slug="kids")`.

Notice that two URLs use the **same** view. That replaces five old views (`kidsbike`, `womensbike`, `mensbike`, `sportsbike`, `accessories`).

### 2. One view that filters step by step

```python
def bike_list(request, slug=None):
    bikes = Bike.objects.select_related("category")

    if slug:
        category = get_object_or_404(Category, slug=slug)
        bikes = bikes.filter(category=category)

    query = request.GET.get("q", "").strip()
    if query:
        bikes = bikes.filter(Q(name__icontains=query) | Q(description__icontains=query))

    sort = request.GET.get("sort", "newest")
    bikes = bikes.order_by(SORT_OPTIONS.get(sort, "-created_at"))

    page = Paginator(bikes, 8).get_page(request.GET.get("page"))
```

Read it like a recipe: start with all bikes, then narrow them down.

* `get_object_or_404`: if someone types a category that does not exist, show "page not found" instead of crashing.
* `request.GET.get("q")`: reads `?q=trail` from the address bar.
* `Q(...) | Q(...)`: "name contains it **or** description contains it". `icontains` ignores upper and lower case.
* `SORT_OPTIONS`: a dictionary that turns a friendly word (`price_low`) into a database order (`price`). Only our words are allowed, so nobody can inject their own.
* `Paginator(bikes, 8)`: split into pages of 8. `get_page` copes with bad page numbers by itself.

### 3. get_absolute_url

```python
def get_absolute_url(self):
    return reverse("shop:bike_detail", args=[self.slug])
```

Now every template can write `{{ bike.get_absolute_url }}`. The bike knows its own address. The admin also gets a "View on site" button for free.

### 4. A context processor for the navbar

The navbar is on every page, and it needs the list of categories. Instead of adding categories to every single view, we write one small function:

```python
def categories(request):
    return {"nav_categories": Category.objects.all()}
```

and register it in `settings.py` under `context_processors`. Now `nav_categories` is available in every template.

### 5. A dropdown made only with CSS

```css
.dropdown-menu { display: none; position: absolute; }
.dropdown:hover .dropdown-menu,
.dropdown:focus-within .dropdown-menu { display: block; }
```

`:focus-within` also opens it for keyboard users who press Tab.

### 6. Keep the search when changing pages

```html
<a href="?page={{ page.next_page_number }}&q={{ query|urlencode }}&sort={{ sort }}">Next</a>
```

Without `q` and `sort` in the link, page 2 would forget what you searched for.

### 7. Detail page with "You might also like"

```python
related = Bike.objects.filter(category=bike.category).exclude(pk=bike.pk)[:3]
```

Same category, but not the bike we are looking at.

## Try it yourself

* Visit `/shop/?q=gravel` and `/shop/?sort=price_high`.
* Visit `/shop/category/unicorns/` and see the 404.
* Add a new category in the admin. It appears in the dropdown straight away.

## Recap

The shop is browsable: categories, search, sort, page numbers, and a page for every bike, all from one list view.

**Next time:** a real contact form that checks what people type and saves their message.
