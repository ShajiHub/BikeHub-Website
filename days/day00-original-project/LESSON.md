# Day 0: Where we start

**Goal:** look honestly at the BikeHub project we built in class, see what works, and write down what we will fix and add over the next 10 days.

This folder is our original project, exactly as we left it. Only two things changed: the photos were shrunk (they were about 100 MB, now about 6 MB) and the private bits were left out (the database with real sign-ups, the `media/uploads` folder and Visual Studio's `.vs` folder). The cartoon picture on the Cart page (`think.jpg`) was also left out, because it is a copyrighted cartoon we cannot publish, so the Cart page shows a plain background here.

## What we already have

| Part | Where | What it does |
|---|---|---|
| Project settings | `bikeWebsiteProj/settings.py` | Turns everything on |
| All the URLs | `bikeWebsiteProj/urls.py` | 17 addresses: home, about, shop, gallery, login, five bike pages... |
| Views | `bw/views.py` | One function per page |
| Models | `bw/models.py` | `User`, `ContactModel`, `siteDataModel` |
| Forms | `bw/forms.py` | signup, login, contact, sitedata |
| Templates | `bw/templates/layout.html`, `bw/templates/pages/*.html` | The pages |
| Style and script | `bw/static/css/style.css`, `bw/static/js/script.js` | The look, and the gallery buttons |

And the good parts are really good: the yellow and red look, the glitchy **BikeHub** title, the hand-written fonts, the photo gallery with column buttons, the store-hours footer.

## Run it

```bash
cd days/day00-original-project
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate        # Mac / Linux
pip install django pillow
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000. If you see `ModuleNotFoundError: No module named 'matplotlib'`, that is our first bug (see below).

## What we will fix

Read these out in the video. Each one says which day fixes it.

1. **`views.py` imports matplotlib** but never uses it. On a fresh computer the site will not even start. *(Day 1)*
2. **Two `logout` functions** and two `logout` URLs. The second quietly replaces the first. *(Day 1)*
3. **Some views return nothing.** If a form has a mistake, `contact`, `login` and `signup` return `None` and Django shows a yellow error page. *(Day 1)*
4. **`sitedata` never saves the picture**, because the form is built with `request.POST` only. Uploaded files live in `request.FILES`. *(Day 1)*
5. **The SECRET_KEY is typed into `settings.py`** and pushed to GitHub. *(Day 1)*
6. **The phone styles almost never work.** The media query asks `-webkit-min-device-pixel-ratio: 2.75`, which means "is the screen very sharp?", not "is the screen small?". *(Day 2)*
7. **Fixed heights, floats and a fixed footer** that covers the page on small screens. *(Day 2)*
8. **Five copies of the same page** (`kidsbike.html`, `womensbike.html` ...), each with six cards that all say "$300.99". *(Days 3 and 4)*
9. **Anyone can open the data page** by typing `admin@gmail.com` with any password. *(Day 3)*
10. **The contact message can only be 100 characters**, and nothing tells the user it was sent. *(Day 5)*
11. **Passwords are saved as plain text.** Anyone who opens the database can read them. *(Day 6)*
12. **The cart page is just a picture.** *(Days 7 and 8)*
13. **`script.js` throws an error on every page except Gallery.** *(Days 1 and 9)*

## The plan

| Day | Topic |
|---|---|
| 1 | Clean up and upgrade |
| 2 | Responsive design (new media queries) |
| 3 | Database models for bikes |
| 4 | Shop catalog: one page for every category |
| 5 | Contact form done properly |
| 6 | Real user accounts |
| 7 | Shopping cart |
| 8 | Checkout and orders |
| 9 | JavaScript power-ups |
| 10 | Testing and launch |

Every day lives in its own folder, so you can always open the day before and compare.
