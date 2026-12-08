# BikeHub

An online bike shop built with Python, Django, HTML, CSS and JavaScript.
It grew, day by day, out of Shajitha's original Django class project (Bike Site).

## Features

* Your original look: yellow navbar, glitch title, store-hours footer, real bike photos
* Works on phones, tablets and laptops (width-based media queries)
* Shop by category, search, sorting, page numbers and a page for every bike
* Shopping cart that works for guests, with "add to cart" that never reloads the page
* Sign up, log in, log out and profile, with safely hashed passwords
* Checkout that saves orders, lowers stock and shows order history
* Contact form that checks input and saves messages
* Gallery with full / two / four column buttons and a click-to-zoom lightbox
* Admin back office for bikes, categories, orders and messages
* 19 automatic tests

## Run it on your computer

```bash
python -m venv venv
venv\Scripts\activate            # Windows
source venv/bin/activate         # Mac / Linux

pip install -r requirements.txt
python manage.py migrate
python manage.py seed_bikes      # demo categories and bikes with our photos
python manage.py createsuperuser # your admin login
python manage.py runserver
```

Open http://127.0.0.1:8000 for the shop and http://127.0.0.1:8000/admin for the back office.

## Run the tests

```bash
python manage.py test
```

## Project map

| Folder | Job |
|---|---|
| `bikeWebsiteProj/` | Settings and the main URL map |
| `bw/` | Your original app: home, about, gallery, contact, the layout, CSS, JavaScript and photos |
| `shop/` | Categories and bikes |
| `accounts/` | Sign up, login, profile |
| `cart/` | The shopping cart |
| `orders/` | Checkout and orders |

To put it online, see [DEPLOY.md](DEPLOY.md).
