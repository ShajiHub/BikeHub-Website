# Day 9: JavaScript power-ups

**Goal:** use JavaScript to make BikeHub feel quick and modern: add to cart without reloading, a toast popup, dark mode, a mobile menu, a gallery lightbox, and an auto-applying sort box.

This day joins the JavaScript topics from class (events, the DOM, functions, arrow functions) with our Django site.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `static/js/main.js` | New | All the JavaScript, in seven small features |
| `templates/base.html` | Changed | Loads `main.js`, adds the toast box, applies saved theme |
| `templates/partials/_navbar.html` | Changed | Menu button, dark mode button, Gallery link, badge id |
| `cart/views.py` | Changed | Answers with JSON when JavaScript asks |
| `pages/views.py`, `pages/urls.py` | Changed | New Gallery page |
| `templates/pages/gallery.html` | New | Photo wall and lightbox |
| `templates/partials/_bike_card.html`, `templates/shop/bike_detail.html` | Changed | Forms get the `js-add-to-cart` class |
| `templates/shop/bike_list.html` | Changed | Sort box gets an id |
| `static/css/style.css` | Changed | Dark mode colours, toast, lightbox, mobile menu |

## A rule we follow: progressive enhancement

Everything already works without JavaScript. JavaScript only makes it nicer. If the script fails to load, "Add to cart" still works as a normal form. This is why we built the plain version first on Day 7.

## Step by step

### 1. Load the script at the end

```html
<script src="{% static 'js/main.js' %}" defer></script>
```

`defer` means "download now, run when the HTML is ready", so our code can find every element.

### 2. Mobile menu: toggle a class

```js
menuToggle.addEventListener("click", () => {
  const isOpen = navLinks.classList.toggle("open");
  menuToggle.setAttribute("aria-expanded", isOpen);
});
```

JavaScript only adds or removes the class `open`. CSS decides what `open` looks like. Keep those two jobs apart.

### 3. Dark mode that remembers

```js
themeToggle.addEventListener("click", () => {
  const isDark = document.documentElement.classList.toggle("dark");
  localStorage.setItem("theme", isDark ? "dark" : "light");
});
```

And in CSS we just swap the variables from Day 2:

```css
html.dark {
  --bg: #0b1120;
  --surface: #1e293b;
  --text: #e2e8f0;
}
```

`localStorage` saves the choice in the browser. A tiny script in the `<head>` reads it before the page draws, so there is no white flash.

### 4. Add to cart with fetch (no page reload)

```js
form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const response = await fetch(form.action, {
    method: "POST",
    body: new FormData(form),
    headers: { "X-Requested-With": "XMLHttpRequest" },
  });
  const data = await response.json();
  document.getElementById("cart-count").textContent = data.cart_count;
  showToast(data.message, !data.ok);
});
```

* `preventDefault()`: stop the normal submit and reload.
* `new FormData(form)`: packs every field, including the hidden CSRF token.
* The header tells Django "this is JavaScript asking".

On the Django side, the view checks that header and answers with JSON:

```python
if request.headers.get("x-requested-with") == "XMLHttpRequest":
    return JsonResponse({"ok": ok, "message": text, "cart_count": len(cart)})
```

Then the badge number changes and a toast pops up, all without leaving the page.

### 5. A toast popup

```js
function showToast(message, isError = false) {
  toast.textContent = message;
  toast.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove("show"), 2500);
}
```

CSS slides it up with `transform` and a `transition`. `clearTimeout` restarts the timer if you click quickly twice.

### 6. Sort as soon as you choose

```js
sortSelect.addEventListener("change", () => sortSelect.form.submit());
```

One line, and the Apply button becomes optional.

### 7. Gallery lightbox with keyboard support

```js
function openAt(index) {
  current = (index + images.length) % images.length; // wrap around
  bigImage.src = images[current].src;
  lightbox.hidden = false;
}

document.addEventListener("keydown", (event) => {
  if (lightbox.hidden) return;
  if (event.key === "Escape") close();
  if (event.key === "ArrowLeft") openAt(current - 1);
  if (event.key === "ArrowRight") openAt(current + 1);
});
```

The `%` (remainder) trick makes "next" after the last picture go back to the first.

## Try it yourself

* Open the browser DevTools, Network tab, and click "Add to cart". You will see the small JSON reply.
* Turn on dark mode, close the tab, open the site again. It stays dark.
* Make the window narrow and use the menu button.
* In DevTools, turn off JavaScript and try "Add to cart". It still works the old way.

## Recap

Events, the DOM, `fetch`, JSON, `localStorage` and keyboard events, all working with Django.

**Next time:** automatic tests, error pages and getting ready to go live.
