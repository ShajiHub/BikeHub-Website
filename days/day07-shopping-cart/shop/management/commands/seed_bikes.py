"""
Fill the shop with demo categories and bikes, using our own photos.

Run it with:  python manage.py seed_bikes
"""
from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from shop.models import Bike, Category

ASSETS = Path(settings.BASE_DIR) / "bw" / "static" / "assets"

CATEGORIES = [
    # (name, description, photo on the Shop tile)
    ("Kids", "Light, safe bikes for young riders.", "assets/kids-bike.jpg"),
    ("Women", "Comfortable frames designed for women riders.", "assets/women-bike.jpg"),
    ("Men", "City, trail and touring bikes for men.", "assets/mens-bike.jpg"),
    ("Sports", "Fast road and mountain bikes for racing and trails.", "assets/sports-bike.jpeg"),
    ("Accessories", "Helmets, lights, locks and more.", "assets/cyan-bike.jpg"),
]

BIKES = [
    # (category, name, price, stock, featured, photo, description)
    ("Kids", "Little Rider 12", "129.00", 8, True, "kids-bike.jpg", "A 12 inch balance-to-pedal bike with removable stabilisers. Perfect first bike for ages 3 to 5."),
    ("Kids", "Junior Explorer 20", "219.00", 6, False, "gallery/11.jpg", "A 20 inch bike with 6 gears and easy-reach brakes for ages 6 to 9."),
    ("Kids", "Teen Trail 24", "289.00", 4, False, "kids-bike.jpeg", "Front suspension and chunky tyres for young riders who love the park."),
    ("Women", "City Breeze", "449.00", 5, True, "gallery/8.jpg", "Step-through frame, front basket and 7 gears. Made for relaxed city rides."),
    ("Women", "Swift Hybrid W", "599.00", 3, False, "gallery/24.jpg", "Light aluminium hybrid that is happy on roads and gravel paths."),
    ("Women", "Comfort Cruiser", "379.00", 7, False, "gallery/9.jpg", "Wide saddle, upright position and a smooth ride for weekends."),
    ("Men", "Urban Commuter", "499.00", 6, True, "gallery/4.jpg", "Mudguards, rack and puncture resistant tyres for the daily ride to work."),
    ("Men", "Trail Master 29", "749.00", 2, False, "gallery/25.jpg", "29 inch wheels, hydraulic disc brakes and 12 speed gearing for the trails."),
    ("Men", "Classic Tourer", "679.00", 0, False, "gallery/6.jpg", "Steel frame touring bike built for long days and heavy bags."),
    ("Sports", "Velocity Road Pro", "1299.00", 3, True, "sports-bike.jpeg", "Carbon fork, 22 gears and a race-ready frame that weighs just 8.5 kg."),
    ("Sports", "Summit MTB", "1099.00", 4, False, "mens-bike.jpg", "Full suspension mountain bike for steep climbs and fast descents."),
    ("Sports", "Gravel King", "949.00", 5, False, "gallery/15.jpg", "Wide gear range and tough tyres for road, gravel and everything in between."),
    ("Accessories", "Safety Helmet", "49.00", 20, False, "gallery/20.jpg", "Lightweight helmet with 18 air vents and an adjustable fit."),
    ("Accessories", "LED Light Set", "29.00", 30, False, "gallery/23.jpg", "Rechargeable front and rear lights with 3 modes."),
    ("Accessories", "Heavy Duty Lock", "39.00", 15, False, "cyan-bike.jpg", "Hardened steel D-lock with two keys and a frame mount."),
]


class Command(BaseCommand):
    help = "Create demo categories and bikes for BikeHub."

    def handle(self, *args, **options):
        categories = {}
        for name, description, cover in CATEGORIES:
            categories[name], _ = Category.objects.update_or_create(
                slug=slugify(name),
                defaults={"name": name, "description": description, "cover": cover},
            )

        for cat, name, price, stock, featured, photo, description in BIKES:
            bike, _ = Bike.objects.update_or_create(
                slug=slugify(name),
                defaults={
                    "category": categories[cat],
                    "name": name,
                    "price": Decimal(price),
                    "stock": stock,
                    "is_featured": featured,
                    "description": description,
                },
            )
            # "Upload" the photo, just like choosing a file in the admin
            if not bike.image:
                with open(ASSETS / photo, "rb") as f:
                    bike.image.save(f"{bike.slug}.jpg", File(f), save=True)

        self.stdout.write(self.style.SUCCESS(
            f"Ready: {Category.objects.count()} categories and {Bike.objects.count()} bikes."
        ))
