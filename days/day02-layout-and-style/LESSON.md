# Day 2: Layout and style

**Goal:** give BikeHub a real look: a navbar, a footer, a hero section and a stylesheet that works on phones and laptops.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `templates/base.html` | Changed | Loads the CSS, includes navbar and footer |
| `templates/partials/_navbar.html` | New | The top menu |
| `templates/partials/_footer.html` | New | The bottom bar |
| `templates/pages/home.html` | Changed | Hero section and three feature cards |
| `templates/pages/about.html` | New | About page |
| `templates/pages/contact.html` | New | Contact page (a simple version for now) |
| `pages/views.py`, `pages/urls.py` | Changed | Two new views and URLs |
| `static/css/style.css` | New | All the styles |
| `static/img/logo.svg`, `hero-bike.svg` | New | Logo and hero picture |

## Step by step

### 1. Static files

"Static" files are files that do not change: CSS, JavaScript, images. In `settings.py` we tell Django where ours are:

```python
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
```

In a template, load the `static` tag first, then use it:

```html
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}">
```

### 2. Break the page into partials

Instead of one long `base.html`, we split out pieces that repeat on every page:

```html
{% include "partials/_navbar.html" %}
<main class="container">
  {% block content %}{% endblock %}
</main>
{% include "partials/_footer.html" %}
```

The underscore in `_navbar.html` is just a habit: it tells us "this is a piece, not a full page".

### 3. Links with the url tag

```html
<li><a href="{% url 'pages:about' %}">About</a></li>
```

If we ever change `about/` to `about-us/` in `urls.py`, every link updates by itself.

### 4. CSS variables (design tokens)

At the top of `style.css`:

```css
:root {
  --dark: #0f172a;
  --accent: #f97316;
  --radius: 14px;
}
.btn { background: var(--accent); border-radius: 999px; }
```

Think of these as named paint pots. Change `--accent` once and every button, link and price changes colour. On Day 9 we use this trick to build dark mode.

### 5. Flexbox for the navbar, Grid for the hero

```css
.navbar { display: flex; justify-content: space-between; align-items: center; }
.hero   { display: grid; grid-template-columns: 1.1fr 1fr; gap: 2rem; }
```

Flexbox lines things up in a row (logo on the left, links on the right). Grid makes columns (text on the left, picture on the right).

### 6. Responsive design with a media query

```css
@media (max-width: 760px) {
  .hero, .two-col { grid-template-columns: 1fr; }
}
```

"When the screen is 760px wide or less, use one column." That is all it takes to make the page phone friendly.

### 7. A sticky footer

```css
body { display: flex; flex-direction: column; min-height: 100vh; }
main { flex: 1; }
```

The `main` area grows to fill the space, so the footer always sits at the bottom, even on short pages.

## Try it yourself

* Change `--accent` to `#2563eb` and watch the whole site turn blue.
* Make the browser window narrow and see the hero stack into one column.

## Recap

The site now has a proper frame: navbar, footer, three pages and a stylesheet built on variables, flexbox and grid.

**Next time:** we create the database tables for categories and bikes, and fill them with demo data.
