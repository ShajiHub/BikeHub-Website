from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountTests(TestCase):
    def test_signup_logs_in_and_hashes_password(self):
        response = self.client.post(reverse("accounts:signup"), {
            "username": "rider",
            "first_name": "Ria",
            "last_name": "Rider",
            "email": "ria@example.com",
            "password1": "Pedal-Power-2025",
            "password2": "Pedal-Power-2025",
        })
        self.assertRedirects(response, reverse("pages:home"))
        user = User.objects.get(username="rider")
        # The old project saved passwords as plain text. Now it is a hash.
        self.assertNotEqual(user.password, "Pedal-Power-2025")
        self.assertTrue(user.check_password("Pedal-Power-2025"))

    def test_profile_needs_login(self):
        response = self.client.get(reverse("accounts:profile"))
        self.assertRedirects(response, reverse("accounts:login") + "?next=" + reverse("accounts:profile"))
