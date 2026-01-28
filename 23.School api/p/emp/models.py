from django.db import models

# Create your models here.
class Company(models.Model):
    name=models.CharField()
    owner=models.CharField()



class Dept(models.Model):
    company=models.ForeignKey(Company,on_delete=models.CASCADE,null=True)
    name=models.CharField()
    hod=models.CharField()


class Employee(models.Model):
    dept=models.ForeignKey(Dept,on_delete=models.CASCADE,null=True)
    name=models.CharField()
    email=models.CharField()
    age=models.CharField()
    city=models.CharField()