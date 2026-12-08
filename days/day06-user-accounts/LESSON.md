# Day 6: User accounts

**Goal:** let people sign up, log in, log out and edit their profile, with passwords stored safely.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `accounts/` | New app | Everything about users |
| `accounts/forms.py` | New | `SignUpForm` and `ProfileForm` |
| `accounts/views.py` | New | `signup` and `profile` views |
| `accounts/urls.py` | New | signup, login, logout, profile |
| `bikehub/settings.py` | Changed | App added, login settings |
| `bikehub/urls.py` | Changed | `accounts/` added |
| `templates/registration/login.html` | New | Login page |
| `templates/accounts/signup.html` | New | Sign up page |
| `templates/accounts/profile.html` | New | Profile page |
| `templates/partials/_navbar.html` | Changed | Shows "Log in / Sign up" or "Hi, name / Log out" |
| `static/css/style.css` | Changed | Auth page styles |

## The big change: no more plain text passwords

The old project had its own `User` model:

```python
db_password = models.CharField(max_length=100)   # stored exactly as typed
```

If the database ever leaked, every password could be read. Django already has a complete user system that stores a **hash**: a one-way scramble. Django can check "does this password match?" but nobody can turn the hash back into the password. We use that instead of building our own.

## Step by step

### 1. A sign up form built on Django's

```python
class SignUpForm(UserCreationForm):
    first_name = forms.CharField(max_length=50)
    last_name = forms.CharField(max_length=50)
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email"]

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email
```

`UserCreationForm` already gives us the two password boxes, checks they match, checks the password is strong enough, and hashes it when saving. We only add name and email, plus a rule so one email cannot sign up twice.

### 2. The sign up view

```python
def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome to BikeHub, {user.first_name}!")
            return redirect("pages:home")
    else:
        form = SignUpForm()
    return render(request, "accounts/signup.html", {"form": form})
```

The same GET/POST/redirect pattern from Day 5. `login(request, user)` logs them in straight away, so they do not have to type their password twice.

### 3. Login and logout for free

```python
path("login/", auth_views.LoginView.as_view(), name="login"),
path("logout/", auth_views.LogoutView.as_view(), name="logout"),
```

Django's `LoginView` looks for a template called `registration/login.html`. We only write the HTML.

In `settings.py`:

```python
LOGIN_URL = "accounts:login"
LOGIN_REDIRECT_URL = "pages:home"
LOGOUT_REDIRECT_URL = "pages:home"
```

### 4. Logout must be a form

In modern Django, logging out is a POST, not a plain link. This stops other websites logging your users out with a hidden link.

```html
<form action="{% url 'accounts:logout' %}" method="post">
  {% csrf_token %}
  <button class="link-button" type="submit">Log out</button>
</form>
```

The `.link-button` class makes the button look like a normal menu link.

### 5. Pages only for logged in users

```python
@login_required
def profile(request):
    ...
```

The `@login_required` decorator is a guard at the door. A visitor who is not logged in gets sent to the login page, and comes back here after logging in.

### 6. Edit an existing object with instance=

```python
form = ProfileForm(request.POST, instance=request.user)
```

`instance=` means "update this user" instead of "create a new one".

### 7. The navbar knows who you are

```html
{% if user.is_authenticated %}
  <a href="{% url 'accounts:profile' %}">Hi, {{ user.first_name|default:user.username }}</a>
{% else %}
  <a href="{% url 'accounts:login' %}">Log in</a>
{% endif %}
```

`user` is available in every template. `|default:` shows the username if there is no first name.

## Try it yourself

* Sign up, log out, log in again.
* Open `/accounts/profile/` while logged out. You are sent to login.
* In the admin, open a user and look at the password field. You will see a hash, not the password.

## Recap

Real accounts, safe passwords, protected pages, and a navbar that changes for each visitor.

**Next time:** a shopping cart that remembers what you picked.
