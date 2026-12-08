# Day 0: Looking back at PythonProj

Before we build anything new, we look honestly at what we already made. This is the "before" picture for the video.

## What PythonProj was

PythonProj (https://github.com/ShajiHub/PythonProj) is a Django bike shop website from 2022, made with Django 4.0. It had:

| Part | What it did |
|---|---|
| `bw` app | One app holding everything |
| `forms.py` | Signup, login, contact and "site data" (add a bike) forms |
| `migrations` | Three tables: `User`, `ContactModel`, `siteDataModel` |
| `urls.py` | Home, about, contact, shop, gallery, login, logout, signup, profile, cart, and one page per category (kids, womens, mens, sports, accessories) |
| `admin.py` | Registered the three models in the admin |

That is a great start. It shows routing, forms, models and the admin all working together.

## What we will improve, and why

We are not throwing the old project away. We are keeping the idea (a bike shop) and rebuilding it the way a professional team would.

1. **Some files never reached GitHub.** `views.py`, `models.py`, `urls.py` inside the app, and the `templates` folder are missing from the repository. Anyone who clones it cannot run it. In BikeHub every file is committed, every day.

2. **Passwords were saved as plain text.** The old `User` model had a `db_password` field that stored exactly what the user typed. If anyone saw the database, they would see every password. BikeHub uses Django's built-in user system, which stores a scrambled "hash" instead.

3. **The secret key and database were committed.** `settings.py` had the `SECRET_KEY` written in it, and `db.sqlite3` (with real sign-up data) was pushed to GitHub. In BikeHub, the key comes from an environment variable and `.gitignore` keeps the database out of Git.

4. **Five views doing the same job.** `kidsbike`, `womensbike`, `mensbike`, `sportsbike` and `accessories` were separate pages. In BikeHub, one view and one URL pattern handle every category: `/shop/category/kids/`, `/shop/category/women/` and so on. Add a new category in the admin and it just works.

5. **Category was free text.** `bikecategory` was a text box, so "Kids", "kids" and "Kid" would be three different categories. BikeHub has a proper `Category` table linked to each bike.

6. **Price as text in the form.** The model used a decimal number but the form used a text box. BikeHub uses `DecimalField` everywhere, so £1299.00 is always a number we can add up.

7. **One app for everything.** BikeHub splits the site into small apps, each with one job: `pages`, `shop`, `accounts`, `cart`, `orders`.

## The 10 day plan

| Day | Topic | You will see |
|---|---|---|
| 1 | Fresh start | A clean project that runs, with safe settings |
| 2 | Layout and style | Navbar, footer, hero, real CSS |
| 3 | Database models | Categories and bikes in the admin, demo data |
| 4 | Shop catalog | Shop page, categories, search, sort, pages, bike detail |
| 5 | Contact form | A form that checks input and saves messages |
| 6 | User accounts | Sign up, log in, log out, profile |
| 7 | Shopping cart | Add, update and remove items |
| 8 | Checkout and orders | Place an order, stock goes down, order history |
| 9 | JavaScript power-ups | Add to cart with no reload, dark mode, mobile menu, gallery |
| 10 | Testing and launch | Automatic tests, error pages, ready to deploy |

Each `dayNN` folder is the complete project as it looks at the end of that day, so you can open any day and run it.
