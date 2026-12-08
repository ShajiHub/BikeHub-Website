# Day 3: Database models and the admin

**Goal:** store categories and bikes in the database, manage them in the admin, fill the shop with demo data, and show featured bikes on the home page.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `shop/` | New app | Everything about products |
| `shop/models.py` | New | `Category` and `Bike` tables |
| `shop/admin.py` | New | A friendly admin screen for bikes |
| `shop/migrations/0001_initial.py` | New | Made by Django from the models |
| `shop/management/commands/seed_bikes.py` | New | Our own command that adds demo bikes |
| `static/img/bikes/*.svg` | New | One picture per category, used when a bike has no photo |
| `bikehub/settings.py` | Changed | `"shop"` added to `INSTALLED_APPS` |
| `pages/views.py` | Changed | Home page now reads featured bikes |
| `templates/pages/home.html` | Changed | Shows a "Featured bikes" grid |
| `templates/partials/_bike_card.html` | New | One reusable product card |
| `static/css/style.css` | Changed | Grid and card styles |

## Step by step

### 1. Create the app

```bash
python manage.py startapp shop
```

Then add `"shop"` to `INSTALLED_APPS` in `settings.py`.

### 2. Two models with a relationship

Old project: one table, and the category was just text.

```python
db_bikecategory = models.CharField(max_length=100)
```

New project: a real `Category` table, and every bike points to one category.

```python
class Category(models.Model):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=60, unique=True)
    description = models.TextField(blank=True)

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

A few words explained:

* **ForeignKey**: "this bike belongs to one category". One category can have many bikes.
* **on_delete=PROTECT**: you cannot delete a category that still has bikes in it. No accidents.
* **slug**: a URL friendly name. "Summit MTB" becomes `summit-mtb`.
* **DecimalField**: exact money. 0.1 + 0.2 is exactly 0.3, not 0.30000000000000004.
* **auto_now_add**: Django fills in the date when the bike is created.

### 3. Little helpers on the model

```python
@property
def image_url(self):
    if self.image:
        return self.image.url
    return static(f"img/{self.category.placeholder}")

@property
def in_stock(self):
    return self.stock > 0
```

A `@property` works like a field in templates: `{{ bike.image_url }}`, `{% if bike.in_stock %}`. If a bike has no photo yet, we show the category picture, so the page never has a broken image.

### 4. Make the tables

```bash
python manage.py makemigrations
python manage.py migrate
```

`makemigrations` writes a "plan" of the change. `migrate` carries out the plan on the database.

### 5. A helpful admin

```python
@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "price", "stock", "is_featured"]
    list_filter = ["category", "is_featured"]
    list_editable = ["price", "stock", "is_featured"]
    search_fields = ["name", "description"]
    prepopulated_fields = {"slug": ["name"]}
```

* `list_display`: columns in the list.
* `list_filter`: a filter panel on the right.
* `list_editable`: change price and stock straight from the list.
* `prepopulated_fields`: the slug fills itself in as you type the name.

This replaces the old "sitedata" page. The admin is safer (staff only) and does much more.

```bash
python manage.py createsuperuser
```

Then visit http://127.0.0.1:8000/admin.

### 6. Our own manage.py command

Typing 15 bikes into the admin for every demo is slow. So we write a command:

```bash
python manage.py seed_bikes
```

It lives in `shop/management/commands/seed_bikes.py`. It uses `update_or_create`, so you can run it again and again without making duplicates.

### 7. Featured bikes on the home page

```python
def home(request):
    featured = Bike.objects.filter(is_featured=True).select_related("category")[:4]
    return render(request, "pages/home.html", {"featured": featured})
```

* `filter(is_featured=True)`: only bikes ticked as featured.
* `select_related("category")`: fetch each bike and its category in one database trip instead of many.
* `[:4]`: at most four.

In the template we loop and include one card per bike:

```html
{% for bike in featured %}
  {% include "partials/_bike_card.html" %}
{% empty %}
  <p>No featured bikes yet.</p>
{% endfor %}
```

## Try it yourself

* In the admin, untick "featured" on a bike and refresh the home page.
* Upload a real photo for one bike and see it replace the drawing.

## Recap

Our data now lives in proper, linked tables. The admin is our back office, and a single command fills the shop.

**Next time:** the shop pages: list, categories, search, sort, pages and a detail page for each bike.
