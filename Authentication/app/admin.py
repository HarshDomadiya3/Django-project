from django.contrib import admin

# Register your models here.

from .models import User

# Register your model
admin.site.register(User)

