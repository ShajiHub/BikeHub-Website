# Day 10: Testing and launch

**Goal:** prove the site works with automatic tests, add friendly error pages, make the settings safe for a real server, and put BikeHub online.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `bw/tests.py`, `shop/tests.py`, `accounts/tests.py`, `cart/tests.py`, `orders/tests.py` | New | 19 tests |
| `bw/templates/404.html`, `500.html` | New | Our own "page not found" and "something broke" pages |
| `bikeWebsiteProj/settings.py` | Changed | WhiteNoise, `STATIC_ROOT`, security settings when `DEBUG` is off |
| `requirements.txt` | Changed | Adds `whitenoise` |
| `README.md` | New | What the project is and how to run it |
| `DEPLOY.md` | New | Step by step to PythonAnywhere |

## Step by step

### 1. Why tests?

Every day we changed things, then clicked around to check nothing broke. That gets slow. A test is a small piece of code that clicks around for us, in a second, every time.

Django gives each test a fresh empty database and a pretend browser called `self.client`.

### 2. A first test

```python
class ContactTests(TestCase):
    def test_short_message_shows_error(self):
        response = self.client.post(reverse("contact"), {
            "db_user_first_name": "Ria",
            "db_user_last_name": "Rider",
            "db_user_email": "ria@example.com",
            "db_user_sub": "Hello",
            "db_user_msg": "hi",
        })
        self.assertContains(response, "at least 10 characters")
        self.assertEqual(ContactModel.objects.count(), 0)
```

Read it like a sentence: post a contact form with a short message, check the page shows our error, check nothing was saved.

### 3. Tests that guard our fixes

Some tests make sure old problems never come back:

```python
def test_signup_logs_in_and_hashes_password(self):
    ...
    user = User.objects.get(username="rider")
    self.assertNotEqual(user.password, "Pedal-Power-2025")      # not plain text
    self.assertTrue(user.check_password("Pedal-Power-2025"))    # but it still works

def test_old_backdoor_is_gone(self):
    self.assertEqual(self.client.get("/sitedata/").status_code, 404)

def test_cannot_add_more_than_stock(self):
    self.add(10)
    self.assertEqual(self.client.session["cart"], {str(self.bike.id): 3})

def test_users_cannot_see_other_peoples_orders(self):
    ...
```

All 19, by app:

| App | What the tests check |
|---|---|
| bw | Pages load, contact saves, short message is refused, sitedata is gone |
| shop | Featured bikes, category filter, search, detail page and 404, photo fallback, out of stock label |
| accounts | Sign-up hashes the password, profile needs login |
| cart | Add and total, stock limit, JSON answer, remove, add needs POST |
| orders | Checkout saves the order and lowers stock, you cannot see other people's orders |

Run them:

```bash
python manage.py test
```

```
Ran 19 tests in 3.1s
OK
```

Try breaking something on purpose (remove `user=request.user` in `order_detail`) and run them again. One goes red. Put it back.

### 4. Our own error pages

Django uses `404.html` and `500.html` from our templates automatically when `DEBUG` is off. Ours keep the BikeHub look and a button back to the shop.

### 5. Settings for a real server

On our laptop `DEBUG` is on. On the server it must be **off**, because the yellow debug page shows our code and settings to anyone.

```python
if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_SSL_REDIRECT = os.environ.get("DJANGO_SSL_REDIRECT", "True") == "True"
    SECURE_HSTS_SECONDS = 3600
    SECURE_CONTENT_TYPE_NOSNIFF = True
```

These make cookies travel only over https and send http visitors to https.

### 6. Static files on the server

With `DEBUG` off, Django stops serving CSS, JavaScript and photos. **WhiteNoise** does it for us:

```python
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    ...
]
STATIC_ROOT = BASE_DIR / "staticfiles"
```

Before going live we collect every static file into one folder:

```bash
python manage.py collectstatic
```

### 7. Check before launch

```bash
DJANGO_DEBUG=False python manage.py check --deploy
```

Django lists anything unsafe. Fix it, run again.

### 8. Go live

`DEPLOY.md` walks through PythonAnywhere (free): clone the repo, make a virtualenv, `pip install -r requirements.txt`, set the secret key, `migrate`, `seed_bikes`, `collectstatic`, point the web app at `bikeWebsiteProj/wsgi.py`, and reload.

## Where we ended up

| Day 0 | Day 10 |
|---|---|
| Phone styles only on very sharp screens | Width-based media queries and a phone menu |
| 5 copy-paste category pages, all "$300.99" | One catalog from the database, with search and sort |
| Passwords in plain text | Django accounts with hashed passwords |
| Data page open to anyone with one email | Django admin with real staff logins |
| Cart was a picture | Session cart, checkout, orders and stock |
| `script.js` errors on most pages | Seven small features, zero errors |
| 100 MB of photos, secret key on GitHub | 6 MB of photos, secrets in environment variables |
| No tests | 19 tests |

Congratulations. BikeHub is a real shop now.
