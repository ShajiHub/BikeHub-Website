from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    """
    A ModelForm builds its fields from the ContactMessage model,
    so we do not repeat every field like the old contactForm did.
    """

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com"}),
            "subject": forms.TextInput(attrs={"placeholder": "What is it about?"}),
            "message": forms.Textarea(attrs={"rows": 5, "placeholder": "Type your message..."}),
        }

    def clean_message(self):
        """Custom check: a message must be at least 10 characters long."""
        message = self.cleaned_data["message"].strip()
        if len(message) < 10:
            raise forms.ValidationError("Please write a little more (at least 10 characters).")
        return message
