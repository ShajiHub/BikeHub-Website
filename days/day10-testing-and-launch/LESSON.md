# Day 10: Testing and launch

**Goal:** prove the site works with automatic tests, add friendly error pages, and make the settings safe for a live server.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `shop/tests.py`, `cart/tests.py`, `accounts/tests.py`, `orders/tests.py`, `pages/tests.py` | New | 18 automatic tests |
| `templates/404.html` | New | "Oops, flat tyre!" page |
| `templates/500.html` | New | "Something went wrong" page |
| `bikehub/settings.py` | Changed | WhiteNoise, `STATIC_ROOT`, production safety |
| `requirements.txt` | Changed | `whitenoise` added |
| `DEPLOY.md` | New | Step by step: put BikeHub online |
| `README.md` | New | How to run the finished project |

## Step by step

### 1. Why tests?

Each time we change something, we would have to click through the whole site to check nothing broke. Tests do that clicking for us, in under a second.

```bash
python manage.py test
```

```text
Ran 18 tests in 0.8s
OK
```

### 2. Anatomy of a test

```python
class CartTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        category = Category.objects.create(name="Men", slug="men")
        cls.bike = Bike.objects.create(category=category, name="Commuter", slug="commuter",
                                       price=Decimal("500.00"), description="City bike", stock=3)

    def test_cannot_add_more_than_stock(self):
        self.client.post(reverse("cart:add", args=[self.bike.id]), {"quantity": 10})
        self.assertEqual(self.client.session["cart"], {str(self.bike.id): 3})
```

Every test has three parts:

1. **Arrange**: make the data (`setUpTestData`). Django uses a fresh, empty test database, so your real data is never touched.
2. **Act**: do something (`self.client.post(...)` is a pretend browser).
3. **Assert**: check the result (`assertEqual`, `assertContains`, `assertRedirects`).

### 3. What our tests prove

| App | What is checked |
|---|---|
| shop | Featured bikes on home, category filter, search, detail page, 404, placeholder picture, out of stock label |
| cart | Add and total, stock limit, JSON reply for JavaScript, remove, GET is refused |
| accounts | Sign up logs you in, **password is hashed**, profile needs login |
| orders | Checkout makes an order, lowers stock, empties cart, and you cannot see other people's orders |
| pages | Valid message saved, short message rejected, all pages load |

The accounts test is the one that proves we fixed the biggest problem from PythonProj:

```python
self.assertNotEqual(user.password, "Pedal-Power-2025")
self.assertTrue(user.check_password("Pedal-Power-2025"))
```

### 4. Friendly error pages

Django uses `templates/404.html` automatically when `DEBUG` is False. Ours extends `base.html`, so the visitor still has the navbar and a way back.

`500.html` is plain HTML on purpose. If the server is broken, we do not want the error page itself to need the database.

### 5. Production settings

```python
if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_SSL_REDIRECT = True
    SECURE_HSTS_SECONDS = 3600
    CSRF_TRUSTED_ORIGINS = [f"https://{host}" for host in ALLOWED_HOSTS]
```

These only switch on for the live site. They make sure cookies only travel over HTTPS and that the browser always uses HTTPS.

Ask Django to check for you:

```bash
DJANGO_DEBUG=False python manage.py check --deploy
```

### 6. Serving CSS and JS on the live server

`runserver` serves static files for us, but a real server does not. WhiteNoise fixes that with one line of middleware:

```python
"whitenoise.middleware.WhiteNoiseMiddleware",
```

Then before going live:

```bash
python manage.py collectstatic
```

This copies every CSS, JS and image file into `staticfiles/`, compressed and with version numbers in the names so browsers always get the newest file.

### 7. Go live

Follow `DEPLOY.md` to put the site on PythonAnywhere (free) step by step.

## Recap of the whole course

| Day | We learnt |
|---|---|
| 1 | Clean project, apps, settings from the environment, template inheritance |
| 2 | Static files, partials, CSS variables, flexbox, grid, media queries |
| 3 | Models, ForeignKey, migrations, the admin, a custom command |
| 4 | URL parameters, filtering, `Q` search, sorting, pagination, context processors |
| 5 | ModelForms, validation, Post/Redirect/Get, messages, CSRF |
| 6 | Django auth, hashed passwords, `@login_required`, POST logout |
| 7 | Sessions, a Cart class, POST-only views, safe redirects |
| 8 | Related models, transactions, row locking, private data |
| 9 | Events, DOM, fetch, JSON, localStorage, keyboard events |
| 10 | Automatic tests, error pages, production settings, deployment |

The finished site is in the `final` folder. Screenshots are in `showcase`.
