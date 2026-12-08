# Day 6: Real user accounts

**Goal:** replace our home-made `User` table, which stored passwords as plain text, with Django's built-in accounts. Passwords become hashes, login uses Django's own view, and the profile page is protected.

## Files today

| File | New or changed | What it does |
|---|---|---|
| `accounts/` | New app | Sign up, log in, log out, profile |
| `accounts/forms.py` | New | `SignUpForm`, `ProfileForm` |
| `accounts/views.py` | New | `signup`, `profile` |
| `accounts/urls.py` | New | Uses Django's `LoginView` and `LogoutView` |
| `accounts/templates/registration/login.html` | New | Our login page (photo on the left) |
| `accounts/templates/accounts/signup.html`, `profile.html` | New | Sign up and profile |
| `bikeWebsiteProj/settings.py` | Changed | Where login sends you |
| `bw/models.py` | Changed | Our old `User` model removed |
| `bw/views.py`, `bw/forms.py`, `bw/urls.py` | Changed | Old login, signup, logout and profile removed |
| `bw/templates/partials/_navbar.html` | Changed | "Hi, name" and a Log out button |

## Why change something that works?

Open the old database and look at the `bw_user` table: every password is right there in plain text. If that file ever leaks (and we had it on GitHub), every user's password leaks too, and people reuse passwords.

Django stores a **hash** instead, something like `pbkdf2_sha256$870000$...`. You can check a password against it, but you cannot turn it back into the password.

## Step by step

### 1. The sign-up form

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

`UserCreationForm` gives us the two password boxes, checks they match, checks the password is not too weak, and hashes it. We just add name and email. Our old "User already exists!" check lives on in `clean_email`.

### 2. Sign up and log in at once

```python
def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome to BikeHub, {user.first_name}!")
            return redirect("home")
    else:
        form = SignUpForm()
    return render(request, "accounts/signup.html", {"form": form})
```

### 3. Login and logout for free

```python
urlpatterns = [
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),
]
```

`LoginView` looks for the template `registration/login.html`. We put our design there.

And in `settings.py`:

```python
LOGIN_URL = "accounts:login"
LOGIN_REDIRECT_URL = "accounts:profile"
LOGOUT_REDIRECT_URL = "home"
```

### 4. Protect the profile

Before, we checked `if "uemail" in request.session` by hand. Now one line does it:

```python
@login_required
def profile(request):
    ...
```

Not logged in? You are sent to the login page, and back to the profile afterwards.

### 5. The navbar knows who you are

`user` is available in every template:

```html
{% if user.is_authenticated %}
  <a href="{% url 'accounts:profile' %}">Hi, {{ user.first_name|default:user.username }}</a>
  <form action="{% url 'accounts:logout' %}" method="post">
    {% csrf_token %}
    <button class="nav-button" type="submit">Log out</button>
  </form>
{% else %}
  <a href="{% url 'accounts:login' %}">Login</a>
  <a href="{% url 'accounts:signup' %}">Sign Up</a>
{% endif %}
```

Log out is a small **form**, not a link. Since Django 5, logging out needs a POST, so another website cannot log you out with a hidden link.

### 6. Remove the old User table

```bash
python manage.py makemigrations bw
python manage.py migrate
```

## Try it

1. Sign up. You land on the home page with "Welcome to BikeHub" and "Hi, yourname" in the menu.
2. Open the admin, Users: the password shows as a hash.
3. Log out and open `/accounts/profile/`: you are sent to login.

**Next:** Day 7, the shopping cart.
