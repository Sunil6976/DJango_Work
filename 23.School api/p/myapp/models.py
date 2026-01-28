from django.db import models

# Create your models here.
class Department(models.Model):
    name=models.CharField()
    hod=models.CharField()


class Student(models.Model):
    dept=models.ForeignKey(Department,on_delete=models.CASCADE,null=True)
    name=models.CharField()
    email=models.CharField()
    age=models.IntegerField
    city=models.CharField()