from django.db import models

# Create your models here.
class Student(models.Model):
    name =models.CharField(max_length=10)
    email=models.EmailField()
    city=models.CharField(max_length=10)
    username=models.CharField(max_length=10)
    age=models.CharField(max_length=10)