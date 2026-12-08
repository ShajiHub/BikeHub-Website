from django.db import models
from django.templatetags.static import static
from django.urls import reverse


class Category(models.Model):
    """A group of bikes, for example Kids, Women, Men, Sports."""

    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=60, unique=True)
    description = models.TextField(blank=True)
    # Picture used when a bike in this category has no photo yet
    placeholder = models.CharField(max_length=40, default="bikes/sports.svg")

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("shop:category", args=[self.slug])


class Bike(models.Model):
    """One product in the shop."""

    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="bikes")
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to="bikes/", blank=True)
    stock = models.PositiveIntegerField(default=5)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("shop:bike_detail", args=[self.slug])

    @property
    def image_url(self):
        """Uploaded photo if there is one, otherwise the category picture."""
        if self.image:
            return self.image.url
        return static(f"img/{self.category.placeholder}")

    @property
    def in_stock(self):
        return self.stock > 0
