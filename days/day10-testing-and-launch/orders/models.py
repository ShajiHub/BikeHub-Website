from django.conf import settings
from django.db import models

from shop.models import Bike


class Order(models.Model):
    """One checkout. It belongs to a user and holds many OrderItems."""

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PAID = "paid", "Paid"
        SHIPPED = "shipped", "Shipped"
        DELIVERED = "delivered", "Delivered"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="orders")
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    address = models.CharField(max_length=250)
    city = models.CharField(max_length=100)
    postcode = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Order #{self.id}"

    @property
    def total(self):
        return sum(item.line_total for item in self.items.all())


class OrderItem(models.Model):
    """One line of an order: which bike, how many, and the price paid."""

    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    bike = models.ForeignKey(Bike, on_delete=models.PROTECT)
    # We copy the price so old orders stay correct if the bike price changes later
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.bike.name}"

    @property
    def line_total(self):
        return self.price * self.quantity
