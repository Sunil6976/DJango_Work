from django.db import models

# Create your models here.
class Role(models.Model):
    name=models.CharField(max_length=10)

class School(models.Model):
    name=models.CharField(max_length=10)
    email=models.CharField(unique=True)
    city=models.CharField(max_length=10)
    year=models.IntegerField()
    