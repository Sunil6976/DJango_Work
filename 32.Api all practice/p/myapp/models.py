from django.db import models

# Create your models here.
class Company(models.Model):
    name=models.CharField(max_length=20)
    location=models.CharField(max_length=20)

class Department(models.Model):
    company=models.ForeignKey(Company,on_delete=models.CASCADE,null=True)
    name=models.CharField(max_length=20)

class Employee(models.Model):
    department=models.ForeignKey(Department,on_delete=models.CASCADE,null=True)
    name=models.CharField(max_length=20)
    email=models.CharField(max_length=20)
    age=models.CharField(max_length=20)
    image=models.ImageField(upload_to='media',null=True)
    