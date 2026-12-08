# BikeHub

An online bike shop built with Python, Django, HTML, CSS and JavaScript.

## Features

* Shop with categories, search, sorting and page numbers
* A detail page for every bike, with "You might also like"
* Shopping cart that works for guests (session based)
* Sign up, log in, log out and profile, with safely hashed passwords
* Checkout that saves orders, lowers stock and shows order history
* Contact form that checks input and saves messages
* Add to cart without reloading, toast messages, dark mode, mobile menu, gallery lightbox
* Admin back office for bikes, categories, orders and messages
* 18 automatic tests

## Run it on your computer

```bash
python -m venv venv
venv\Scripts\activate            # Windows
source venv/bin/activate         # Mac / Linux

pip install -r requirements.txt
python manage.py migrate
python manage.py seed_bikes      # demo categories and bikes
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
| `bikehub/` | Settings and the main URL map |
| `pages/` | Home, about, gallery, contact |
| `shop/` | Categories and bikes |
| `accounts/` | Sign up, login, profile |
| `cart/` | The shopping cart |
| `orders/` | Checkout and orders |
| `templates/` | All HTML |
| `static/` | CSS, JavaScript and images |

To put it online, see [DEPLOY.md](DEPLOY.md).
