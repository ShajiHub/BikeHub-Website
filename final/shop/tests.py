from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Bike, Category


class ShopTests(TestCase):
    """Run with: python manage.py test"""

    @classmethod
    def setUpTestData(cls):
        cls.kids = Category.objects.create(name="Kids", slug="kids", placeholder="bikes/kids.svg")
        cls.sports = Category.objects.create(name="Sports", slug="sports")
        cls.small = Bike.objects.create(
            category=cls.kids, name="Tiny Rider", slug="tiny-rider",
            price=Decimal("99.00"), description="A small bike", is_featured=True,
        )
        cls.fast = Bike.objects.create(
            category=cls.sports, name="Speedster", slug="speedster",
            price=Decimal("999.00"), description="A fast road bike", stock=0,
        )

    def test_home_shows_featured_bikes(self):
        response = self.client.get(reverse("pages:home"))
        self.assertContains(response, "Tiny Rider")
        self.assertNotContains(response, "Speedster")

    def test_category_page_only_shows_that_category(self):
        response = self.client.get(reverse("shop:category", args=["kids"]))
        self.assertContains(response, "Tiny Rider")
        self.assertNotContains(response, "Speedster")

    def test_search(self):
        response = self.client.get(reverse("shop:bike_list"), {"q": "road"})
        self.assertContains(response, "Speedster")
        self.assertNotContains(response, "Tiny Rider")

    def test_detail_page_and_404(self):
        self.assertContains(self.client.get(self.small.get_absolute_url()), "£99.00")
        self.assertEqual(self.client.get("/shop/bike/does-not-exist/").status_code, 404)

    def test_placeholder_image_used_when_no_photo(self):
        self.assertIn("img/bikes/kids.svg", self.small.image_url)

    def test_out_of_stock_label(self):
        self.assertFalse(self.fast.in_stock)
        self.assertContains(self.client.get(self.fast.get_absolute_url()), "Out of stock")
