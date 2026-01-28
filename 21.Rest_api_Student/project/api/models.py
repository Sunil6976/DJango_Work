from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField()
    email=models.CharField()
    city=models.CharField()
    age=models.IntegerField()