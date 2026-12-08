# Day 1: Clean up and upgrade

**Goal:** make the project start on any computer, fix the bugs that crash pages, and stop keeping secrets in the code. The site looks the same today. We are cleaning the kitchen before we cook.

## Files today

| File | New or changed | What changed |
|---|---|---|
| `requirements.txt` | New | The list of packages to install |
| `.gitignore` | New | Keeps the database, uploads and `.vs` out of Git |
| `.env.example` | New | Shows which secret values the site needs |
| `shrink_images.py` | New | The script that shrank our photos |
| `bikeWebsiteProj/settings.py` | Changed | Secrets come from environment variables |
| `bikeWebsiteProj/urls.py` | Changed | Now just sends everything to `bw/urls.py` |
| `bw/urls.py` | New | The app's own URL list |
| `bw/views.py` | Changed | Unused imports gone, every view returns a page |
| `bw/forms.py`, `bw/models.py` | Changed | Small fixes (price is now a number) |
| `bw/templates/...` | Changed | Links use `{% url %}` |
| `bw/static/js/script.js` | Changed | No more errors on pages without a gallery |

## Step by step

### 1. requirements.txt

Instead of telling everyone "please install Django and Pillow", we write it down once:

```
Django>=5.2,<5.3
Pillow>=10.0
```

Now anyone can run `pip install -r requirements.txt`.

### 2. Keep secrets out of the code

Before, `settings.py` had the real secret key in it. Now it reads it from the computer's environment, with a safe default for our own laptop:

```python
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-only-key-change-me")
DEBUG = os.environ.get("DJANGO_DEBUG", "True") == "True"
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")
```

`.gitignore` stops `db.sqlite3`, `media/` and `.vs/` from going to GitHub. Our old database had real passwords in plain text, so it must never be shared.

### 3. Each app owns its URLs

The project `urls.py` becomes tiny:

```python
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("bw.urls")),
]
```

and `bw/urls.py` holds our pages. Every path now ends with `/`, and the second `logout` line is gone.

### 4. Every view returns a page

Old `contact` view, in short:

```python
if request.method == 'POST':
    if submitted_form.is_valid():
        ...
        return render(...)
    # form not valid: nothing is returned -> error page!
```

New version: build the form, and always fall through to one `render` at the end.

```python
def contact(request):
    if request.method == "POST":
        cform = contactForm(request.POST)
        if cform.is_valid():
            ContactModel.objects.create(...)
            return render(request, "pages/contact.html", {"contactForm": contactForm(), "Message": "Message saved"})
    else:
        cform = contactForm()
    return render(request, "pages/contact.html", {"contactForm": cform})
```

If the form has a mistake, the same form goes back to the page with its error messages.

### 5. Simpler login code

We used to turn the user into JSON and back just to read the name. `.first()` gives us the row directly:

```python
member = User.objects.filter(db_email=user_email, db_password=user_pwd).first()
if member:
    request.session["ufirstname"] = member.db_first_name
```

### 6. Uploads need request.FILES

```python
form = sitedataForm(request.POST, request.FILES)
```

Without the second part, Django never sees the uploaded picture. And the form also needs `enctype="multipart/form-data"`.

### 7. Links with the url tag

```html
<a href="{% url 'about' %}">About</a>
```

If we ever rename the address in `urls.py`, every link follows.

### 8. A safe script.js

The gallery code looked for gallery elements on every page and crashed when they were not there. Now it checks first:

```js
const gallery = document.getElementById("galleryContainer");
if (gallery) {
  // gallery code
}
```

### 9. Smaller photos

`shrink_images.py` resizes every photo to at most 1400px wide. 100 MB became about 6 MB, and pages load many times faster.

## Try it

```bash
pip install -r requirements.txt
python manage.py runserver
```

Send the contact form with an empty field: you now see an error under the field, not a crash.

**Next:** Day 2, the same look on every screen size.
