# BikeHub Website

**Our Django class project, grown one day at a time into a real online bike shop.**

This repository starts from the original class project, [Bike-Python-Proj-Orig](https://github.com/ShajiHub/Bike-Python-Proj-Orig), and improves that same code step by step. It keeps the same project (`bikeWebsiteProj`), the same app (`bw`), the same look and the same photos, and adds a database catalog, accounts, a cart, checkout, JavaScript, tests and new media queries so it works on every screen.

**See the finished result:** [Showcase page](https://shajihub.github.io/BikeHub-Website/) · [final/](final/) folder · [screenshots](docs/screenshots/)

![BikeHub home page](docs/screenshots/01-home.jpg)

## How this repository is organised

Like our class folders, every day has its own folder. Each folder is the **whole project as it looks at the end of that day**, plus a `LESSON.md` that explains what changed and why, in plain English with examples.

```
BikeHub-Website/
├── days/
│   ├── day00-original-project/      the class project as we left it
│   ├── day01-clean-up-and-upgrade/
│   ├── day02-responsive-design/
│   ├── ...
│   └── day10-testing-and-launch/
├── final/                           the finished website, ready to run or deploy
└── docs/                            the showcase page and screenshots
```

## The 10 day roadmap

| Day | Folder | What we build | Key ideas |
|---|---|---|---|
| 0 | [day00-original-project](days/day00-original-project/LESSON.md) | Look at what we have | What works, what to fix |
| 1 | [day01-clean-up-and-upgrade](days/day01-clean-up-and-upgrade/LESSON.md) | A project that starts anywhere and never crashes | requirements.txt, environment variables, app URLs, views that always return |
| 2 | [day02-responsive-design](days/day02-responsive-design/LESSON.md) | The same look on every screen | Partials, CSS variables, grid, **width-based media queries** |
| 3 | [day03-database-models](days/day03-database-models/LESSON.md) | Bikes in the database | Models, ForeignKey, migrations, admin, custom command |
| 4 | [day04-shop-catalog](days/day04-shop-catalog/LESSON.md) | One catalog for every category | URL parameters, `Q` search, sorting, pagination |
| 5 | [day05-contact-form](days/day05-contact-form/LESSON.md) | A contact form that really works | ModelForm, validation, Post/Redirect/Get, messages |
| 6 | [day06-user-accounts](days/day06-user-accounts/LESSON.md) | Sign up, log in, profile | Django auth, hashed passwords, `@login_required` |
| 7 | [day07-shopping-cart](days/day07-shopping-cart/LESSON.md) | Cart with add, update, remove | Sessions, a Cart class, context processors |
| 8 | [day08-checkout-orders](days/day08-checkout-orders/LESSON.md) | Checkout and order history | Related models, transactions, stock control |
| 9 | [day09-javascript-power-ups](days/day09-javascript-power-ups/LESSON.md) | Phone menu, no-reload cart, lightbox | Events, `fetch`, JSON, `data-` attributes |
| 10 | [day10-testing-and-launch](days/day10-testing-and-launch/LESSON.md) | Tests and going live | `TestCase`, error pages, WhiteNoise, `check --deploy` |

## The media queries, in one picture

The original used `-webkit-min-device-pixel-ratio: 2.75`, which asks how **sharp** a screen is. Now we ask how **wide** it is:

| Width | What changes |
|---|---|
| 1024px and narrower | Gallery goes from 4 columns to 2, footer to 2 columns |
| 769px to 1024px | Hero title shrinks to fit its half of the screen |
| 768px and narrower | Hero, About rows and Login stack; the menu becomes a ☰ button |
| 480px and narrower | Gallery 1 column, categories become chips, footer centred |

## Run the final site

```bash
cd final
python -m venv venv
venv\Scripts\activate            # Windows
source venv/bin/activate         # Mac / Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_bikes
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000. Any day folder runs the same way (from Day 3 on, run `seed_bikes` too).

Run the tests with `python manage.py test`. Put it online with [final/DEPLOY.md](final/DEPLOY.md).

## Notes

* The original database is not included: it held real sign-ups with plain-text passwords.
* Photos were shrunk from about 100 MB to about 6 MB with `shrink_images.py`.
* The cartoon on the original Cart page is left out because it is copyrighted.
