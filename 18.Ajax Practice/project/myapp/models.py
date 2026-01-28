from django.db import models

class Student(models.Model):
    name=models.CharField()
    email=models.CharField()
    city=models.CharField()
    age=models.CharField()


    def __str__(self):
        return self.name