# Day 2: Responsive design

**Goal:** keep our look (yellow, red, navy, cream and the three fun fonts) but rebuild the layout so it works on a phone, a tablet and a laptop. The big change today is the **media queries**.

## Files today

| File | New or changed | What changed |
|---|---|---|
| `bw/templates/layout.html` | Changed | Clean base page, no Bootstrap or jQuery |
| `bw/templates/partials/_navbar.html` | New | The menu, used on every page |
| `bw/templates/partials/_footer.html` | New | Store hours and icons, used on every page |
| `bw/templates/pages/*.html` | Changed | Same content, new layout classes |
| `bw/static/css/style.css` | Rewritten | Colour variables, flexbox and grid, new media queries |

## Step by step

### 1. The viewport line

Without this line in `<head>`, a phone pretends to be a 980px-wide screen and shrinks everything:

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

### 2. Partials: write it once

The navbar and footer were copied into the layout as long blocks. Now they are their own files:

```html
{% include "partials/_navbar.html" %}
<main>
  {% block content %}{% endblock %}
</main>
{% include "partials/_footer.html" %}
```

We also dropped Bootstrap and jQuery. They were loaded on every page but we only used a tiny part of them.

### 3. Highlight the page you are on

```html
{% with page=request.resolver_match.url_name %}
  <a class="{% if page == 'about' %}active{% endif %}" href="{% url 'about' %}">About</a>
{% endwith %}
```

`url_name` is the `name=` we gave the path in `urls.py`.

### 4. Colours in one place

Our colours were typed again and again (`#f5d017` appears many times in the old file). Now they are variables at the top of `style.css`:

```css
:root {
  --yellow: #f5d017;
  --ink: #1d1710;
  --cream: #f9f9e3;
  --red: #c50000;
  --navy: #1b226e;
}
.siteNav { background: var(--yellow); }
```

Change one line and the whole site follows.

### 5. Flexbox and grid instead of floats and fixed heights

Old home page: `float: left`, `height: 600px`, and the text spilled out on small screens. New:

```css
.mainContainer {
  display: grid;
  grid-template-columns: 1fr 1fr;   /* two halves side by side */
  gap: 1rem;
}
```

No fixed heights, so the boxes grow with their content. The footer is no longer `position: fixed`, so it stops covering the page.

## The new media queries

This is the part to slow down for in the video.

### What was wrong

```css
@media only screen and (-webkit-min-device-pixel-ratio: 2.75) {
  /* phone styles */
}
```

`device-pixel-ratio` asks **"how many real dots does the screen use for one CSS pixel?"**. It does not ask how wide the screen is. Many phones have a ratio of 2 or 3, some laptops have 2, and a desktop monitor has 1. So the "phone" styles hit some phones and some laptops, and missed lots of phones. Also it only worked in Chrome and Safari (the `-webkit-` part).

### What we do now

We ask about the **width**, from big to small:

```css
/* Laptops and big tablets (1024px and narrower) */
@media (max-width: 1024px) {
  .columnGallery { flex: 50%; }           /* 4 gallery columns become 2 */
}

/* Tablets (768px and narrower) */
@media (max-width: 768px) {
  .mainContainer,
  .imageContainer,
  .loginContainer { grid-template-columns: 1fr; }   /* side by side becomes stacked */
}

/* Phones (480px and narrower) */
@media (max-width: 480px) {
  .siteNav1 { display: grid; grid-template-columns: repeat(3, 1fr); }
  .columnGallery { flex: 100%; }          /* 1 gallery column */
  .footer-grid { grid-template-columns: 1fr; text-align: center; }
}
```

### A range: only between two widths

Between 769px and 1024px the hero is still two halves side by side, so each half is narrow and the big **BIKEHUB** title would spill out. A query with **both** `min-width` and `max-width` only applies inside that range:

```css
@media (min-width: 769px) and (max-width: 1024px) {
  .siteTitle h1 { font-size: 4.6vw; letter-spacing: 2px; }
  .tagline { font-size: 1.2vw; letter-spacing: 1px; }
}
```

And the normal title size uses `calc()`, because it lives in half the screen:

```css
.siteTitle h1 { font-size: clamp(2.5rem, calc(9vw - 2.5rem), 6rem); }
```

`clamp(smallest, preferred, biggest)`: the size follows the screen, but never goes below 2.5rem or above 6rem.

### How to explain it

A simple way to explain it: **the normal CSS is the laptop design. Each media query says "when the screen is this narrow or narrower, change these few things."** A 375px phone matches all three, so it gets every change. A 900px tablet only matches the first two.

### Try it yourself

1. Open the site in Chrome and press **F12**.
2. Click the phone-and-tablet icon (Toggle device toolbar).
3. Drag the width from 1200 down to 360 and watch:
   - at 1024: the gallery goes from 4 columns to 2 and the hero title shrinks to fit its half,
   - at 768: the hero, about rows and login photo stack on top of each other,
   - at 480: the menu becomes a 3 by 3 grid, the gallery goes to 1 column, the footer centres.

## Recap

- One layout file, partials for the navbar and footer.
- Colours as CSS variables.
- Grid and flexbox, no fixed heights.
- Media queries ask about **width**, at 1024, 768 and 480.

**Next:** Day 3, put our bikes in the database.
