from django.contrib import admin
from .models import Student

# Without decorator
admin.site.register(Student)
