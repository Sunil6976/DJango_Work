from django.db import models

# Create your models here.
class Department(models.Model):
    name=models.CharField(max_length=10)

class Employee(models.Model):
    name=models.CharField(max_length=10)
    email=models.EmailField()
    city=models.CharField(max_length=10)
    post=models.CharField(max_length=10)
    department =models.ForeignKey(Department,on_delete=models.CASCADE,null=True)