# Day 5: The contact form

**Goal:** replace the static contact page with a form that checks the input, shows friendly errors, saves the message, and says "thank you".

## Files today

| File | New or changed | What it does |
|---|---|---|
| `pages/models.py` | New | `ContactMessage` table |
| `pages/forms.py` | New | `ContactForm`, a ModelForm with its own check |
| `pages/admin.py` | New | Read messages in the admin |
| `pages/migrations/0001_initial.py` | New | Made by Django |
| `pages/views.py` | Changed | The contact view handles GET and POST |
| `templates/pages/contact.html` | Changed | Real form |
| `templates/partials/_form_field.html` | New | One field with its label and errors, reused by every form |
| `templates/partials/_messages.html` | New | Shows "success" and "error" banners |
| `templates/base.html` | Changed | Includes the messages partial |
| `static/css/style.css` | Changed | Form and alert styles |

## Step by step

### 1. The model

```python
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
```

`EmailField` checks the email looks right. `TextField` has no length limit, so long messages are fine (the old one stopped at 100 characters).

### 2. A ModelForm

Old way: write each field again in `forms.py`, then copy each value into the model by hand in the view.

New way: let the form read the model.

```python
class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
```

### 3. Our own validation rule

```python
def clean_message(self):
    message = self.cleaned_data["message"].strip()
    if len(message) < 10:
        raise forms.ValidationError("Please write a little more (at least 10 characters).")
    return message
```

Any method called `clean_<fieldname>` runs automatically when we call `form.is_valid()`. If it raises `ValidationError`, the message appears under that field.

### 4. The view: GET, POST, redirect

```python
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks! Your message has been sent.")
            return redirect("pages:contact")
    else:
        form = ContactForm()
    return render(request, "pages/contact.html", {"form": form})
```

Three paths:

1. **First visit (GET):** show an empty form.
2. **Sent with mistakes (POST, not valid):** show the form again, with what they typed and the errors.
3. **Sent correctly (POST, valid):** save, add a success message, and **redirect**.

Why redirect? If we just showed the page after saving, pressing refresh would send the form again and save a second copy. This pattern is called Post/Redirect/Get.

### 5. The messages framework

`messages.success(...)` stores a one-time note. On the next page, `_messages.html` shows it once and then it is gone:

```html
{% for message in messages %}
  <div class="alert alert-{{ message.tags }}">{{ message }}</div>
{% endfor %}
```

`message.tags` is `success`, `error`, `info` or `warning`, so each gets its own colour.

### 6. One partial for every form field

```html
<div class="form-field{% if field.errors %} has-error{% endif %}">
  <label for="{{ field.id_for_label }}">{{ field.label }}</label>
  {{ field }}
  {% for error in field.errors %}<small class="error">{{ error }}</small>{% endfor %}
</div>
```

We loop through the form and include this for each field. Login, signup, profile and checkout will all reuse it.

### 7. CSRF

```html
<form method="post">
  {% csrf_token %}
```

Every POST form needs this. It proves the form came from our site, not from a trick page somewhere else.

## Try it yourself

* Send the form empty. Every field shows an error.
* Type "Hi" as the message. You get our custom error.
* Send a proper message, then find it in the admin under "Contact messages".

## Recap

We learnt ModelForms, custom validation, Post/Redirect/Get, flash messages and CSRF.

**Next time:** user accounts done safely with Django's built-in login system.
