from django.db import models

# Create your models here.

class Streame(models.Model):
    name=models.CharField()
    code=models.CharField()

    def __str__(self):
        return self.name

class Course(models.Model):
    streame=models.ForeignKey(Streame,on_delete=models.CASCADE,null=True)
    name=models.CharField()
    duration=models.CharField()

    def __str__(self):
        return self.name

class Student(models.Model):
    course=models.ForeignKey(Course,on_delete=models.CASCADE,null=True)
    name=models.CharField()
    email=models.CharField()
    city=models.CharField()
    section=models.CharField()
    image=models.ImageField(upload_to='images',null=True)
    pdf=models.FileField(upload_to='pdf',null=True)

    def __str__(self):
        return self.name