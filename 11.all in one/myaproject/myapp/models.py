from django.db import models

# Create your models here.
class Department(models.Model):
    name=models.CharField(max_length=10)

    def __str__(self):
        return self.name 




class Employee(models.Model):
    first_name=models.CharField(max_length=10)
    last_name=models.CharField(max_length=10)
    email=models.EmailField()
    age=models.CharField(max_length=10)
    city=models.CharField(max_length=10)
    image=models.ImageField(upload_to='media',null=True)
    gender=models.CharField(max_length=10,null=True)
    skill =models.CharField(null=True)
    department =models.ForeignKey(Department,on_delete=models.CASCADE,null=True)
    pdf =models.FileField(upload_to='pdfs',null=True)

    def __str__(self):
        return self.first_name    