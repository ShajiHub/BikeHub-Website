# Day 9: JavaScript power-ups

**Goal:** make the site feel quicker and friendlier with small bits of plain JavaScript: a phone menu, add to cart without a page reload, a popup message, a sort box that applies itself, and a photo lightbox for our gallery.

Every feature first checks that its HTML is on the page, so `script.js` never throws an error on pages that do not use it.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `bw/static/js/script.js` | Rewritten | Seven small features |
| `bw/templates/layout.html` | Changed | Toast box |
| `bw/templates/partials/_navbar.html` | Changed | Menu button for phones |
| `bw/templates/pages/gallery.html` | Changed | Buttons use `data-width`, lightbox added |
| `bw/templates/partials/_bike_card.html`, `shop/.../bike_detail.html` | Changed | `js-add-to-cart` class |
| `cart/views.py` | Changed | Answers with JSON when JavaScript asks |
| `bw/static/css/style.css` | Changed | Menu, toast, lightbox, phone menu media query |

## Step by step

### 1. A menu button for phones

In the navbar:

```html
<button class="menu-toggle" id="menu-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links">&#9776;</button>
<ul class="siteNav1" id="nav-links"> ... </ul>
```

```js
const menuToggle = document.getElementById("menu-toggle");
const navLinks = document.getElementById("nav-links");

if (menuToggle && navLinks) {
  menuToggle.addEventListener("click", () => {
    const isOpen = navLinks.classList.toggle("open");
    menuToggle.setAttribute("aria-expanded", isOpen);
  });
}
```

And the CSS: on screens 768px and narrower the links hide until the button is pressed.

```css
@media (max-width: 768px) {
  .menu-toggle { display: block; }
  .siteNav1 { display: none; flex-basis: 100%; }                           /* links are hidden ... */
  .siteNav1.open { display: grid; grid-template-columns: repeat(3, 1fr); }  /* ... until the button opens them */
}

@media (max-width: 480px) {
  .siteNav1.open { grid-template-columns: repeat(2, 1fr); }   /* 2 per row on phones */
}
```

This is Day 2's media query idea again: the laptop design is normal, the phone changes only a few things.

### 2. Add to cart without reloading

```js
document.querySelectorAll(".js-add-to-cart").forEach((form) => {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const response = await fetch(form.action, {
      method: "POST",
      body: new FormData(form),                    // includes the csrf token
      headers: { "X-Requested-With": "XMLHttpRequest" },
    });
    const data = await response.json();
    document.getElementById("cart-count").textContent = data.cart_count;
    showToast(data.message, !data.ok);
  });
});
```

The view checks who is asking:

```python
if request.headers.get("x-requested-with") == "XMLHttpRequest":
    return JsonResponse({"ok": ok, "message": text, "cart_count": len(cart)})
```

JavaScript gets JSON. A browser with JavaScript turned off still gets the normal redirect, so nothing breaks. If `fetch` fails, the script falls back to a normal submit.

### 3. Toast

A small box at the bottom of the screen that shows for 2.5 seconds:

```js
function showToast(message, isError = false) {
  toast.textContent = message;
  toast.classList.toggle("error", isError);
  toast.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove("show"), 2500);
}
```

### 4. Sort applies itself

```js
const sortSelect = document.getElementById("sort-select");
if (sortSelect) {
  sortSelect.addEventListener("change", () => sortSelect.form.submit());
}
```

### 5. Messages fade away

```js
document.querySelectorAll(".messages .msg").forEach((msg) => {
  setTimeout(() => msg.classList.add("fade-out"), 4000);
});
```

### 6. Our gallery buttons, without onclick

Before: `onclick="two()"`, `onclick="four()"` and three functions. Now each button says its own width:

```html
<button class="btngrid" data-width="50%">Two columns</button>
```

```js
buttons.forEach((button) => {
  button.addEventListener("click", () => {
    columns.forEach((column) => (column.style.flex = button.dataset.width));
  });
});
```

One loop instead of three functions.

### 7. Lightbox

Click a gallery photo and it opens big on a dark background. Arrows (or the keyboard's left and right keys) move between photos, Esc or a click on the background closes it.

```js
function openAt(index) {
  current = (index + images.length) % images.length;   // wrap around at the ends
  bigImage.src = images[current].src;
  lightbox.hidden = false;
}
```

## Try it

1. Make the window narrow: the ☰ button appears and opens the menu.
2. Add a bike from the shop: the badge changes and a toast pops up, no reload.
3. Gallery: press Two columns, then Four columns, then click a photo and use the arrow keys.
4. Press F12 > Console on every page: no red errors.

**Next:** Day 10, tests and launch.
