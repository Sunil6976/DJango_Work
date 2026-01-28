from django.db import models

# Create your models here.
class Student(models.Model):
    first_name=models.CharField(max_length=10)
    last_name=models.CharField(max_length=10)
    age=models.IntegerField()
    email=models.EmailField(unique=True)
    city=models.CharField(max_length=10)
    standard=models.IntegerField()
    mobile=models.CharField(max_length=10)

