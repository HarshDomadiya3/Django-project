from django.db import models

# Create your models here.
class User(models.Model):
    Firstname=models.CharField(max_length=20)
    Lastname=models.CharField(max_length=20)
    Email=models.EmailField(max_length=50)
    Contact=models.CharField(max_length=15)
    Password=models.CharField(max_length=20)
    # Confirm_Password=models.CharField(max_length=20)
    def __str__(self):
        return self.Firstname