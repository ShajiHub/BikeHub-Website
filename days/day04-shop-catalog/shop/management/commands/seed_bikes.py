"""
Fill the database with demo categories and bikes.

Run it with:  python manage.py seed_bikes
"""
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils.text import slugify

from shop.models import Bike, Category

CATEGORIES = [
    ("Kids", "Light, safe bikes for young riders.", "bikes/kids.svg"),
    ("Women", "Comfortable frames designed for women riders.", "bikes/women.svg"),
    ("Men", "City, trail and touring bikes for men.", "bikes/men.svg"),
    ("Sports", "Fast road and mountain bikes for racing and trails.", "bikes/sports.svg"),
    ("Accessories", "Helmets, lights, locks and more.", "bikes/accessories.svg"),
]

BIKES = [
    # (category, name, price, stock, featured, description)
    ("Kids", "Little Rider 12", "129.00", 8, True, "A 12 inch balance-to-pedal bike with removable stabilisers. Perfect first bike for ages 3 to 5."),
    ("Kids", "Junior Explorer 20", "219.00", 6, False, "A 20 inch bike with 6 gears and easy-reach brakes for ages 6 to 9."),
    ("Kids", "Teen Trail 24", "289.00", 4, False, "Front suspension and chunky tyres for young riders who love the park."),
    ("Women", "City Breeze", "449.00", 5, True, "Step-through frame, front basket and 7 gears. Made for relaxed city rides."),
    ("Women", "Swift Hybrid W", "599.00", 3, False, "Light aluminium hybrid that is happy on roads and gravel paths."),
    ("Women", "Comfort Cruiser", "379.00", 7, False, "Wide saddle, upright position and a smooth ride for weekends."),
    ("Men", "Urban Commuter", "499.00", 6, True, "Mudguards, rack and puncture resistant tyres for the daily ride to work."),
    ("Men", "Trail Master 29", "749.00", 2, False, "29 inch wheels, hydraulic disc brakes and 12 speed gearing for the trails."),
    ("Men", "Classic Tourer", "679.00", 0, False, "Steel frame touring bike built for long days and heavy bags."),
    ("Sports", "Velocity Road Pro", "1299.00", 3, True, "Carbon fork, 22 gears and a race-ready frame that weighs just 8.5 kg."),
    ("Sports", "Summit MTB", "1099.00", 4, False, "Full suspension mountain bike for steep climbs and fast descents."),
    ("Sports", "Gravel King", "949.00", 5, False, "Wide gear range and tough tyres for road, gravel and everything in between."),
    ("Accessories", "Safety Helmet", "49.00", 20, False, "Lightweight helmet with 18 air vents and an adjustable fit."),
    ("Accessories", "LED Light Set", "29.00", 30, False, "Rechargeable front and rear lights with 3 modes."),
    ("Accessories", "Heavy Duty Lock", "39.00", 15, False, "Hardened steel D-lock with two keys and a frame mount."),
]


class Command(BaseCommand):
    help = "Create demo categories and bikes for BikeHub."

    def handle(self, *args, **options):
        categories = {}
        for name, description, placeholder in CATEGORIES:
            category, _ = Category.objects.update_or_create(
                slug=slugify(name),
                defaults={"name": name, "description": description, "placeholder": placeholder},
            )
            categories[name] = category

        for cat, name, price, stock, featured, description in BIKES:
            Bike.objects.update_or_create(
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

        self.stdout.write(self.style.SUCCESS(
            f"Ready: {Category.objects.count()} categories and {Bike.objects.count()} bikes."
        ))
