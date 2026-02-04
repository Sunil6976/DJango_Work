from django.db import models

# Create your models here.
class Univercity(models.Model):
    name=models.CharField(max_length=30)
    center=models.CharField(max_length=20)
    
    def __str__(self):
        return self.name

class School(models.Model):
    univercity=models.ForeignKey(Univercity,on_delete=models.CASCADE,null=True)
    name=models.CharField(max_length=30)
    level=models.CharField(max_length=10)

    def __str__(self):
        return self.name

class Student(models.Model):
    school=models.ForeignKey(School,on_delete=models.CASCADE,null=True)
    name=models.CharField(max_length=20)
    email=models.CharField(max_length=20)
    age=models.IntegerField()
    image=models.ImageField(upload_to='media',null=True)

    def __str__(self):
        return self.name
