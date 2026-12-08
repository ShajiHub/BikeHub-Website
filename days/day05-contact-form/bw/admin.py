from django.contrib import admin

from bw.models import ContactModel, User

# Register your models here.
admin.site.register(User)


@admin.register(ContactModel)
class ContactModelAdmin(admin.ModelAdmin):
    """Day 5: read and tick off contact messages."""
    list_display = ["db_user_sub", "db_user_first_name", "db_user_email", "created_at", "is_read"]
    list_filter = ["is_read"]
    list_editable = ["is_read"]
    search_fields = ["db_user_first_name", "db_user_last_name", "db_user_email", "db_user_msg"]

