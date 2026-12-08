from django.db import models
from django.templatetags.static import static
from django.urls import reverse


class Category(models.Model):
    """Kids, Women, Men, Sports, Accessories. Before, this was free text."""

    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=60, unique=True)
    description = models.TextField(blank=True)
    # The photo on the Shop page tile, from bw/static/assets/
    cover = models.CharField(max_length=100, default="assets/bike.jpg")

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("shop:category", args=[self.slug])

    @property
    def cover_url(self):
        return static(self.cover)


class Bike(models.Model):
    """One product. This replaces the old siteDataModel."""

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
        """The uploaded photo, or the category photo if there is none yet."""
        if self.image:
            return self.image.url
        return self.category.cover_url

    @property
    def in_stock(self):
        return self.stock > 0
