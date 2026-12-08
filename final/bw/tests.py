from django.test import TestCase
from django.urls import reverse

from .models import ContactModel

MESSAGE = {
    "db_user_first_name": "Ria",
    "db_user_last_name": "Rider",
    "db_user_email": "ria@example.com",
    "db_user_sub": "Sizes",
}


class ContactTests(TestCase):
    def test_valid_message_is_saved(self):
        response = self.client.post(reverse("contact"), {**MESSAGE, "db_user_msg": "Which size suits a 7 year old?"}, follow=True)
        self.assertEqual(ContactModel.objects.count(), 1)
        self.assertContains(response, "Your message has been sent")

    def test_short_message_shows_error(self):
        response = self.client.post(reverse("contact"), {**MESSAGE, "db_user_msg": "Hi"})
        self.assertEqual(ContactModel.objects.count(), 0)
        self.assertContains(response, "at least 10 characters")


class PageTests(TestCase):
    def test_pages_load(self):
        for name in ["home", "about", "gallery", "contact"]:
            self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_old_backdoor_is_gone(self):
        # Day 0 had /sitedata/, open to anyone who typed admin@gmail.com
        self.assertEqual(self.client.get("/sitedata/").status_code, 404)
