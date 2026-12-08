from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage


class ContactTests(TestCase):
    def test_valid_message_is_saved(self):
        response = self.client.post(reverse("pages:contact"), {
            "name": "Ria", "email": "ria@example.com",
            "subject": "Sizes", "message": "Which size suits a 7 year old?",
        }, follow=True)
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertContains(response, "Your message has been sent")

    def test_short_message_shows_error(self):
        response = self.client.post(reverse("pages:contact"), {
            "name": "Ria", "email": "ria@example.com", "subject": "Hi", "message": "Hi",
        })
        self.assertEqual(ContactMessage.objects.count(), 0)
        self.assertContains(response, "at least 10 characters")

    def test_pages_load(self):
        for name in ["pages:home", "pages:about", "pages:gallery", "pages:contact"]:
            self.assertEqual(self.client.get(reverse(name)).status_code, 200)
