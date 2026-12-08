# Day 1: A fresh, clean start

**Goal:** create a brand new Django project called `bikehub` that runs, keeps secrets out of the code, and is ready to grow.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `requirements.txt` | New | The list of packages the project needs |
| `.gitignore` | New | Tells Git which files never to upload |
| `.env.example` | New | A sample of the secret settings for the live server |
| `bikehub/settings.py` | New | Project settings, now reading secrets from the environment |
| `bikehub/urls.py` | New | The main URL map |
| `pages/urls.py`, `pages/views.py` | New | Our first app and its home page |
| `templates/base.html` | New | The master page every other page will extend |
| `templates/pages/home.html` | New | The home page |

## Step by step

### 1. Make a virtual environment

A virtual environment is a private box of Python packages just for this project, so it never clashes with other projects.

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac / Linux
source venv/bin/activate
```

### 2. Install Django and list it in requirements.txt

```text
Django>=5.2,<5.3
Pillow>=10.0
```

```bash
pip install -r requirements.txt
```

Django 5.2 is a "long term support" version, which means it gets security fixes until 2028. Pillow lets Django handle images, which we need on Day 3.

### 3. Create the project and the first app

```bash
django-admin startproject bikehub .
python manage.py startapp pages
```

The dot at the end means "create it here", so we do not get a folder inside a folder like the old `bikeWebsiteProj/bikeWebsiteProj`.

A **project** is the whole website. An **app** is one part of it with one job. `pages` will hold the simple pages: home, about, contact.

### 4. Keep secrets out of the code

Old way (PythonProj):

```python
SECRET_KEY = 'django-insecure-...'   # typed straight into the file
DEBUG = True
ALLOWED_HOSTS = []
```

New way (BikeHub):

```python
import os

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-only-key-change-me")
DEBUG = os.environ.get("DJANGO_DEBUG", "True") == "True"
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")
```

`os.environ.get("NAME", default)` means: "look for a setting called NAME on this computer; if there is none, use the default". On your laptop the defaults are fine. On the live server we set real values, and they are never in GitHub.

### 5. One shared templates folder

In `settings.py`:

```python
"DIRS": [BASE_DIR / "templates"],
```

Now all HTML lives in one `templates` folder at the top of the project, which is easy to find.

### 6. Our first URL, view and template

`bikehub/urls.py` sends everything to the `pages` app:

```python
path("", include("pages.urls")),
```

`pages/urls.py`:

```python
app_name = "pages"
urlpatterns = [
    path("", views.home, name="home"),
]
```

`app_name` gives the URLs a surname. Later we write `{% url 'pages:home' %}` and Django builds the link for us, so we never type `/` by hand.

`pages/views.py`:

```python
def home(request):
    return render(request, "pages/home.html")
```

### 7. Template inheritance

`base.html` is the frame. It has "blocks", which are holes that child pages fill in:

```html
<title>{% block title %}BikeHub{% endblock %}</title>
...
{% block content %}{% endblock %}
```

`home.html` says "I am a base.html, and here is my content":

```html
{% extends "base.html" %}
{% block content %}
  <h1>Welcome to BikeHub</h1>
{% endblock %}
```

### 8. .gitignore

```text
db.sqlite3
media/
.env
__pycache__/
```

These are local files. The database has private data, `media` has uploads, `.env` has secrets. Git will now ignore them.

### 9. Run it

```bash
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000 and you see "Welcome to BikeHub".

## Try it yourself

* Change the heading text in `home.html` and refresh the page.
* Stop the server and run `python manage.py check`. It should say "no issues".

## Recap

We have a clean project, one app, a master template, safe settings, and a `.gitignore`. Small, but solid.

**Next time:** we make it look like a real shop with a navbar, footer and CSS.
