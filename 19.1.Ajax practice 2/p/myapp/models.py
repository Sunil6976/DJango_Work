from django.db import models

# Create your models here.
class Student(models.Model):
    f_name=models.CharField()
    l_name=models.CharField()
    email=models.CharField()
    city=models.CharField()
    

    def __str__(self):
        return self.f_name