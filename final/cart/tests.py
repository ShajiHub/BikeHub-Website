from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from shop.models import Bike, Category


class CartTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        category = Category.objects.create(name="Men", slug="men")
        cls.bike = Bike.objects.create(
            category=category, name="Commuter", slug="commuter",
            price=Decimal("500.00"), description="City bike", stock=3,
        )

    def add(self, quantity, **extra):
        return self.client.post(reverse("cart:add", args=[self.bike.id]), {"quantity": quantity}, **extra)

    def test_add_and_total(self):
        self.add(2)
        response = self.client.get(reverse("cart:detail"))
        self.assertContains(response, "Commuter")
        self.assertContains(response, "$1000.00")

    def test_cannot_add_more_than_stock(self):
        self.add(10)
        self.assertEqual(self.client.session["cart"], {str(self.bike.id): 3})

    def test_ajax_add_returns_json(self):
        response = self.add(1, HTTP_X_REQUESTED_WITH="XMLHttpRequest")
        self.assertEqual(response.json()["cart_count"], 1)

    def test_remove(self):
        self.add(1)
        self.client.post(reverse("cart:remove", args=[self.bike.id]))
        self.assertEqual(self.client.session["cart"], {})

    def test_add_needs_post(self):
        self.assertEqual(self.client.get(reverse("cart:add", args=[self.bike.id])).status_code, 405)
