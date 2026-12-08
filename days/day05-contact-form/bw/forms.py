from django import forms

from .models import ContactModel

class signupForm(forms.Form):
    fname = forms.CharField(max_length=50, label='Enter your First Name')
    lname = forms.CharField(max_length=50, label='Enter your Last Name')
    email = forms.CharField(max_length=100, label='Enter Your Email', widget=forms.EmailInput)
    password = forms.CharField(max_length=100, label='Enter your password', widget=forms.PasswordInput)

class loginForm(forms.Form):
    useremail = forms.CharField(max_length=100, label='Enter your Email', widget=forms.EmailInput)
    userpassword = forms.CharField(max_length=100, label='Enter your password', widget=forms.PasswordInput)

class contactForm(forms.ModelForm):
    """
    Day 5: a ModelForm. It reads its fields from ContactModel, and
    form.save() writes the row, so the view no longer copies each value by hand.
    """

    class Meta:
        model = ContactModel
        fields = ["db_user_first_name", "db_user_last_name", "db_user_email", "db_user_sub", "db_user_msg"]
        labels = {
            "db_user_first_name": "First name",
            "db_user_last_name": "Last name",
            "db_user_email": "Email",
            "db_user_sub": "Subject",
            "db_user_msg": "Your message",
        }
        widgets = {
            "db_user_email": forms.EmailInput(attrs={"placeholder": "you@example.com"}),
            "db_user_msg": forms.Textarea(attrs={"rows": 5, "placeholder": "Type your message..."}),
        }

    def clean_db_user_msg(self):
        """Our own rule: a message must be at least 10 characters."""
        message = self.cleaned_data["db_user_msg"].strip()
        if len(message) < 10:
            raise forms.ValidationError("Please write a little more (at least 10 characters).")
        return message
