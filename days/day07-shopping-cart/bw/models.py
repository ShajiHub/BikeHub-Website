
from django.db import models

# Day 6: our own User model (with plain text passwords) is gone.
# Accounts now use Django's built-in User, which stores a password hash.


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
