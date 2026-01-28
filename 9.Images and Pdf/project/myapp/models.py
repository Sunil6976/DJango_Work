from django.db import models

# Create your models here.
class Employee(models.Model):
    first_name=models.CharField(max_length=10)
    last_name=models.CharField(max_length=10)
    email=models.CharField(max_length=10)
    city=models.CharField(max_length=10)
    age=models.CharField(max_length=10)
    dob=models.DateField()
    dept=models.CharField(max_length=10)
    job =models.CharField(max_length=10)
    image =models.ImageField(upload_to='image',null=True,default='test.png')
    gender=models.CharField(max_length=10,null=True)
    skills =models.CharField(max_length=10,null=True)


def __str__(self):
    return self.f_name

