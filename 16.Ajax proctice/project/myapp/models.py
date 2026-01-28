from django.db import models

# Create your models here.
class Employee(models.Model):
    first_name=models.CharField(max_length=10)
    last_name=models.CharField(max_length=10)
    email=models.EmailField()
    age=models.IntegerField()
    city =models.CharField(max_length=10)