from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=20)

    def __str__(self):
        return self.name

class Country(models.Model):
    name=models.CharField(max_length=20)

    def __str__(self):
        return self.name

class State(models.Model):
    name=models.CharField(max_length=20)
    country=models.ForeignKey(Country,on_delete=models.CASCADE,null=True)

    def __str__(self):
        return self.name

class City(models.Model):
    name=models.CharField(max_length=20)
    state=models.ForeignKey(State,on_delete=models.CASCADE,null=True)

    def __str__(self):
        return self.name