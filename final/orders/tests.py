from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from shop.models import Bike, Category

from .models import Order

ADDRESS = {"full_name": "Ria Rider", "email": "ria@example.com",
           "address": "1 Wheel Street", "city": "Spoke Town", "postcode": "BK1 2HB"}


class CheckoutTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        category = Category.objects.create(name="Sports", slug="sports")
        cls.bike = Bike.objects.create(
            category=category, name="Gravel King", slug="gravel-king",
            price=Decimal("900.00"), description="Gravel bike", stock=5,
        )
        cls.user = User.objects.create_user("ria", password="Pedal-Power-2025")

    def test_checkout_creates_order_and_reduces_stock(self):
        self.client.force_login(self.user)
        self.client.post(reverse("cart:add", args=[self.bike.id]), {"quantity": 2})
        response = self.client.post(reverse("orders:checkout"), ADDRESS)

        order = Order.objects.get()
        self.assertRedirects(response, reverse("orders:success", args=[order.id]))
        self.assertEqual(order.total, Decimal("1800.00"))
        self.bike.refresh_from_db()
        self.assertEqual(self.bike.stock, 3)
        self.assertEqual(self.client.session["cart"], {})

    def test_users_cannot_see_other_peoples_orders(self):
        order = Order.objects.create(user=self.user, **ADDRESS)
        other = User.objects.create_user("sam", password="Pedal-Power-2025")
        self.client.force_login(other)
        self.assertEqual(self.client.get(reverse("orders:detail", args=[order.id])).status_code, 404)
