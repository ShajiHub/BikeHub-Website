
from django.db import models

# Create your models here.
class User(models.Model):
    db_first_name = models.CharField(max_length=50)
    db_last_name = models.CharField(max_length=50)
    db_email = models.CharField(max_length=100)
    db_password = models.CharField(max_length=100)
    """ like
    CREATE TABLE "User" ("id" serial NOT NULL PRIMARY KEY,
    "db_first_name" varchar(50) NOT NULL,"db_last_name" varchar(50) NOT NULL,
    "db_email" varchar(100) NOT NULL,"db_password" varchar(50) NOT NULL);
    """
    def __str__(self):
        return self.db_first_name + " " + self.db_last_name

class ContactModel(models.Model):
    """A message from the Contact page."""

    db_user_first_name = models.CharField(max_length=50)
    db_user_last_name = models.CharField(max_length=50)
    db_user_email = models.EmailField(max_length=100)        # Day 5: checks it looks like an email
    db_user_sub = models.CharField(max_length=100)
    db_user_msg = models.TextField()                         # Day 5: no more 100 character limit
    created_at = models.DateTimeField(auto_now_add=True)     # Day 5: when it was sent
    is_read = models.BooleanField(default=False)             # Day 5: tick it in the admin

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.db_user_sub} ({self.db_user_first_name} {self.db_user_last_name})"


# Day 3: siteDataModel moved to the new shop app as Category + Bike.
