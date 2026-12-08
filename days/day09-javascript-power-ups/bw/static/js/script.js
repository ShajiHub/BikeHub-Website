/* =========================================================
   BikeHub JavaScript
   Day 1: made the gallery code safe on every page.
   Day 9: grew into small features. Each one checks that its
          HTML is on the page before it runs.
   ========================================================= */

/* ---------- 1. Mobile menu: open and close the nav links ---------- */
const menuToggle = document.getElementById("menu-toggle");
const navLinks = document.getElementById("nav-links");

if (menuToggle && navLinks) {
  menuToggle.addEventListener("click", () => {
    const isOpen = navLinks.classList.toggle("open");
    menuToggle.setAttribute("aria-expanded", isOpen);
  });
}

/* ---------- 2. Toast: a small popup message ---------- */
const toast = document.getElementById("toast");
let toastTimer;

function showToast(message, isError = false) {
  toast.textContent = message;
  toast.classList.toggle("error", isError);
  toast.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove("show"), 2500);
}

/* ---------- 3. Add to cart without reloading the page (fetch) ---------- */
document.querySelectorAll(".js-add-to-cart").forEach((form) => {
  form.addEventListener("submit", async (event) => {
    event.preventDefault(); // stop the normal page reload

    const button = form.querySelector("button");
    button.disabled = true;

    try {
      const response = await fetch(form.action, {
        method: "POST",
        body: new FormData(form), // includes the csrf token and quantity
        headers: { "X-Requested-With": "XMLHttpRequest" },
      });
      const data = await response.json();

      document.getElementById("cart-count").textContent = data.cart_count;
      showToast(data.message, !data.ok);
    } catch (error) {
      form.submit(); // if anything goes wrong, fall back to a normal submit
    } finally {
      button.disabled = false;
    }
  });
});

/* ---------- 4. Sort dropdown: apply as soon as it changes ---------- */
const sortSelect = document.getElementById("sort-select");

if (sortSelect) {
  sortSelect.addEventListener("change", () => sortSelect.form.submit());
}

/* ---------- 5. Hide Django messages after a few seconds ---------- */
document.querySelectorAll(".messages .msg").forEach((msg) => {
  setTimeout(() => msg.classList.add("fade-out"), 4000);
});

/* ---------- 6. Gallery: your full / two / four column buttons ---------- */
const galleryContainer = document.getElementById("galleryContainer");

if (galleryContainer) {
  const columns = galleryContainer.querySelectorAll(".columnGallery");
  const buttons = galleryContainer.querySelectorAll(".btngrid");

  buttons.forEach((button) => {
    button.addEventListener("click", () => {
      // data-width="50%" on the button tells us the column width
      columns.forEach((column) => (column.style.flex = button.dataset.width));
      buttons.forEach((b) => b.classList.remove("active"));
      button.classList.add("active");
    });
  });
}

/* ---------- 7. Gallery lightbox: click a photo to see it big ---------- */
const lightbox = document.getElementById("lightbox");

if (lightbox) {
  const images = Array.from(document.querySelectorAll(".columnGallery img"));
  const bigImage = document.getElementById("lightbox-img");
  let current = 0;

  function openAt(index) {
    current = (index + images.length) % images.length; // wrap around at the ends
    bigImage.src = images[current].src;
    bigImage.alt = images[current].alt;
    lightbox.hidden = false;
  }

  function close() {
    lightbox.hidden = true;
  }

  images.forEach((img, index) => img.addEventListener("click", () => openAt(index)));
  lightbox.querySelector(".lightbox-close").addEventListener("click", close);
  lightbox.querySelector(".lightbox-prev").addEventListener("click", () => openAt(current - 1));
  lightbox.querySelector(".lightbox-next").addEventListener("click", () => openAt(current + 1));

  // A click on the dark background closes it
  lightbox.addEventListener("click", (event) => {
    if (event.target === lightbox) close();
  });

  // Keyboard: Esc, left arrow, right arrow
  document.addEventListener("keydown", (event) => {
    if (lightbox.hidden) return;
    if (event.key === "Escape") close();
    if (event.key === "ArrowLeft") openAt(current - 1);
    if (event.key === "ArrowRight") openAt(current + 1);
  });
}
