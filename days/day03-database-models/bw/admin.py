from django.contrib import admin

from bw.models import ContactModel, User

# Register your models here.
admin.site.register(User)
admin.site.register(ContactModel)

