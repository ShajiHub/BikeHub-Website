
from django.core.files import File
from django.db import models
from PIL import Image
from django.contrib.auth.models import User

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
    db_user_first_name = models.CharField(max_length=50)
    db_user_last_name = models.CharField(max_length=50)
    db_user_email = models.CharField(max_length=100)
    db_user_sub = models.CharField(max_length=100)
    db_user_msg = models.CharField(max_length=100)
    def __str__(self):
        return self.db_user_first_name + " " + self.db_user_last_name

class siteDataModel(models.Model):
    db_bikeimage = models.ImageField(upload_to='uploads/', blank=True, null=True)
    db_biketitle = models.CharField(max_length=100)
    db_bikeprice = models.DecimalField(max_digits=10, decimal_places=2)
    db_bikeinfo = models.CharField(max_length=100)
    db_bikecategory = models.CharField(max_length=100)
    def __str__(self):
        return self.db_biketitle + " " + str(self.db_bikeprice) + " " + self.db_bikeinfo+ " " + self.db_bikecategory