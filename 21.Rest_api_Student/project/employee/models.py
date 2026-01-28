from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField()
    dept=models.CharField()
    c_name=models.CharField()
