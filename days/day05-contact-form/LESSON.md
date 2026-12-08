# Day 5: The contact form, done properly

**Goal:** turn our contact form into a ModelForm, accept long messages, check the input, tell the visitor it worked, and read messages in the admin.

## Files today

| File | New or changed | What changed |
|---|---|---|
| `bw/models.py` | Changed | `ContactModel`: real email field, long message, date, "read" tick |
| `bw/migrations/0004_contact_upgrade.py` | New | Updates the table |
| `bw/forms.py` | Changed | `contactForm` is now a ModelForm with its own check |
| `bw/views.py` | Changed | Save, message, redirect |
| `bw/templates/partials/_messages.html` | New | Shows "Thanks!" and other messages |
| `bw/templates/layout.html` | Changed | Includes the messages partial |
| `bw/templates/pages/contact.html` | Changed | Shows errors under each field |
| `bw/admin.py` | Changed | A proper inbox |

## Step by step

### 1. A better model

```python
class ContactModel(models.Model):
    db_user_first_name = models.CharField(max_length=50)
    db_user_last_name = models.CharField(max_length=50)
    db_user_email = models.EmailField(max_length=100)
    db_user_sub = models.CharField(max_length=100)
    db_user_msg = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]
```

- `EmailField` checks it looks like an email.
- `TextField` has no length limit. Before, a message over 100 characters was rejected.
- `created_at` and `is_read` make the admin a real inbox.

We kept our `db_user_...` names, so old messages still fit.

```bash
python manage.py migrate
```

### 2. A ModelForm

A ModelForm builds its fields from the model, and `form.save()` writes the row:

```python
class contactForm(forms.ModelForm):
    class Meta:
        model = ContactModel
        fields = ["db_user_first_name", "db_user_last_name", "db_user_email", "db_user_sub", "db_user_msg"]
        labels = {"db_user_first_name": "First name", ...}
```

### 3. Our own rule

Any method named `clean_<field>` runs automatically:

```python
def clean_db_user_msg(self):
    message = self.cleaned_data["db_user_msg"].strip()
    if len(message) < 10:
        raise forms.ValidationError("Please write a little more (at least 10 characters).")
    return message
```

### 4. Save, message, redirect

```python
def contact(request):
    if request.method == "POST":
        cform = contactForm(request.POST)
        if cform.is_valid():
            cform.save()
            messages.success(request, "Thanks! Your message has been sent. We will reply soon.")
            return redirect("contact")
    else:
        cform = contactForm()
    return render(request, "pages/contact.html", {"contactForm": cform})
```

Why redirect? If we just render the page after a POST and the visitor presses refresh, the browser sends the form **again** and we get a duplicate. Redirecting turns the last request into a normal GET. This is called **Post/Redirect/Get**.

### 5. Show messages on any page

`partials/_messages.html`:

```html
{% if messages %}
  <div class="messages">
    {% for message in messages %}
      <p class="msg msg-{{ message.tags }}">{{ message }}</p>
    {% endfor %}
  </div>
{% endif %}
```

It is included in `layout.html`, so every page can show a message from now on. We will use it a lot on Days 6, 7 and 8.

### 6. The admin inbox

```python
@admin.register(ContactModel)
class ContactModelAdmin(admin.ModelAdmin):
    list_display = ["db_user_sub", "db_user_first_name", "db_user_email", "created_at", "is_read"]
    list_filter = ["is_read"]
    list_editable = ["is_read"]
```

## Try it

1. Send "hi" as the message: you see the 10 character error.
2. Send a real message: a green "Thanks!" appears and the form is empty.
3. Press refresh: nothing is sent twice.
4. Open the admin and tick it as read.

**Next:** Day 6, real user accounts with safe passwords.
