from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=10)
    age=models.CharField(max_length=10)
    email=models.CharField(max_length=10)
    city = models.CharField(max_length=10)
    image=models.ImageField(upload_to='media',null=True)