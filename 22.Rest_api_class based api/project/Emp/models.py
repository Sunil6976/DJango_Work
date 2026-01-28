from django.db import models

# Create your models here.
class Dept(models.Model):
    name=models.CharField()
    hod=models.CharField()


class Emp(models.Model):
    dep=models.ForeignKey(Dept,on_delete=models.CASCADE)
    name=models.CharField()
    email=models.CharField()
    age=models.IntegerField()