from django.db import models

# Create your models here.
class Student(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100,unique=True)
    contact=models.CharField(max_length=10,unique=True)
    def __str__(self):
        return self.first_name


    