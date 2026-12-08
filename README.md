# BikeHub Website

**From PythonProj to a complete online bike shop, one day at a time.**

This repository takes the 2022 Django project [PythonProj](https://github.com/ShajiHub/PythonProj) and rebuilds it, step by step, into a modern shop with a catalogue, accounts, a cart, checkout, JavaScript extras and automatic tests.

**See the finished result:** [Showcase page](https://shajihub.github.io/BikeHub-Website/) · [final/](final/) folder · [screenshots](docs/screenshots/)

![BikeHub home page](docs/screenshots/01-home.png)

## How this repository is organised

Like our class folders, every day has its own folder. Each folder is the **whole project as it looks at the end of that day**, plus a `LESSON.md` that explains what changed and why, in plain English with examples.

```
BikeHub-Website/
├── days/
│   ├── day00-review-old-project/   what PythonProj had, and what we will improve
│   ├── day01-fresh-start/
│   ├── day02-layout-and-style/
│   ├── ...
│   └── day10-testing-and-launch/
├── final/                          the finished website, ready to run or deploy
└── docs/                           the showcase page and screenshots
```

## The 10 day roadmap

| Day | Folder | What we build | Key ideas |
|---|---|---|---|
| 0 | [day00-review-old-project](days/day00-review-old-project/LESSON.md) | Look back at PythonProj | What to keep, what to fix |
| 1 | [day01-fresh-start](days/day01-fresh-start/LESSON.md) | A clean project that runs | venv, apps, settings from the environment, `.gitignore`, template inheritance |
| 2 | [day02-layout-and-style](days/day02-layout-and-style/LESSON.md) | Navbar, footer, hero, About, Contact | Static files, partials, CSS variables, flexbox, grid, media queries |
| 3 | [day03-database-models](days/day03-database-models/LESSON.md) | Categories, bikes, admin, demo data | Models, ForeignKey, migrations, admin options, custom command |
| 4 | [day04-shop-catalog](days/day04-shop-catalog/LESSON.md) | Shop, categories, search, sort, detail | URL parameters, `Q` search, pagination, context processors |
| 5 | [day05-contact-form](days/day05-contact-form/LESSON.md) | Working contact form | ModelForm, validation, Post/Redirect/Get, messages, CSRF |
| 6 | [day06-user-accounts](days/day06-user-accounts/LESSON.md) | Sign up, log in, profile | Django auth, hashed passwords, `@login_required` |
| 7 | [day07-shopping-cart](days/day07-shopping-cart/LESSON.md) | Cart with add, update, remove | Sessions, a Cart class, POST-only views |
| 8 | [day08-checkout-orders](days/day08-checkout-orders/LESSON.md) | Checkout and order history | Related models, transactions, stock control |
| 9 | [day09-javascript-power-ups](days/day09-javascript-power-ups/LESSON.md) | No-reload cart, dark mode, mobile menu, gallery | Events, DOM, `fetch`, JSON, `localStorage` |
| 10 | [day10-testing-and-launch](days/day10-testing-and-launch/LESSON.md) | Tests, error pages, go-live settings | `TestCase`, 404/500 pages, WhiteNoise, deployment |

## Run any day

Open a terminal in the day's folder (or `final/`) and run:

```bash
python -m venv venv
venv\Scripts\activate            # Windows
source venv/bin/activate         # Mac / Linux

pip install -r requirements.txt
python manage.py migrate
python manage.py seed_bikes      # from Day 3 onwards
python manage.py createsuperuser # optional, for the admin
python manage.py runserver
```

Then open http://127.0.0.1:8000.

To see exactly what changed between two days, compare their folders, for example:

```bash
git diff --no-index days/day06-user-accounts days/day07-shopping-cart
```

## Built with

Python 3.10+, Django 5.2 LTS, SQLite, HTML, CSS (variables, flexbox, grid), plain JavaScript, WhiteNoise.

## Author

Shajitha Begam · https://github.com/ShajiHub
