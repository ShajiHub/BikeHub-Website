# Day 3: Database models for bikes

**Goal:** stop typing bikes into HTML. Bikes and categories now live in the database, and the Django admin replaces our old "sitedata" page.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `shop/` | New app | Everything about bikes |
| `shop/models.py` | New | `Category` and `Bike` |
| `shop/admin.py` | New | Manage bikes in the admin |
| `shop/management/commands/seed_bikes.py` | New | Fills the shop with 15 bikes and our photos |
| `bikeWebsiteProj/settings.py` | Changed | `shop` added to `INSTALLED_APPS`, media settings |
| `bw/models.py` | Changed | `siteDataModel` removed |
| `bw/views.py`, `bw/urls.py`, `bw/forms.py` | Changed | sitedata page and the admin@gmail.com shortcut removed |
| `bw/templates/partials/_bike_card.html` | New | One bike card, reused everywhere |
| `bw/templates/pages/home.html` | Changed | Shows featured bikes |

## Step by step

### 1. A new app

```bash
python manage.py startapp shop
```

Then add `"shop"` to `INSTALLED_APPS`. Why a new app? `bw` is our website pages. Bikes are a separate job, so they get their own home.

### 2. The models

Our old `siteDataModel` had the category as free text, so "Kids", "kids" and "Kid" would be three different categories. Now a category is its own table:

```python
class Category(models.Model):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=60, unique=True)
    description = models.TextField(blank=True)
    cover = models.CharField(max_length=100, default="assets/bike.jpg")


class Bike(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="bikes")
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to="bikes/", blank=True)
    stock = models.PositiveIntegerField(default=5)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
```

Things to point out:

- **ForeignKey**: each bike belongs to one category. `related_name="bikes"` lets us write `category.bikes.all()`.
- **slug**: a URL-friendly name, like `city-breeze`. We use it in addresses on Day 4.
- **DecimalField** for money. Never a float: `0.1 + 0.2` is not exactly `0.3` with floats.
- **PROTECT**: you cannot delete a category that still has bikes.

A small helper, so a bike with no photo uses its category photo:

```python
@property
def image_url(self):
    if self.image:
        return self.image.url
    return self.category.cover_url
```

### 3. Migrate

```bash
python manage.py makemigrations
python manage.py migrate
```

This also deletes the old `siteDataModel` table.

### 4. The admin replaces sitedata

```python
@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "price", "stock", "is_featured"]
    list_filter = ["category", "is_featured"]
    list_editable = ["price", "stock", "is_featured"]
    prepopulated_fields = {"slug": ["name"]}
```

Before, typing `admin@gmail.com` with **any** password opened the data page. The Django admin needs a real staff account:

```bash
python manage.py createsuperuser
```

Then open http://127.0.0.1:8000/admin/.

### 5. Fill the shop

`seed_bikes` creates 5 categories and 15 bikes, using the photos we already had in `bw/static/assets/`:

```bash
python manage.py seed_bikes
```

### 6. Featured bikes on the home page

```python
def home(request):
    featured = Bike.objects.filter(is_featured=True).select_related("category")[:4]
    return render(request, "pages/home.html", {"featured": featured})
```

```html
{% for bike in featured %}
  {% include "partials/_bike_card.html" %}
{% endfor %}
```

`select_related` fetches each bike's category in the same query, so 4 bikes cost 1 query, not 5.

## Try it

Open the admin, change the price of "City Breeze", and refresh the home page. The card changes. No HTML was touched.

**Next:** Day 4, one shop page for every category.
