from django.db import models

# Create your models here.
class Department(models.Model):
    name=models.CharField()

    def __str__(self):
        return self.name


class Student(models.Model):
    departments=models.ForeignKey(Department,on_delete=models.CASCADE,null=True)
    first_name =models.CharField(max_length=10)
    last_name=models.CharField()
    email=models.CharField()
    city=models.CharField()
    gender=models.CharField(null=True)
    course=models.CharField(null=True)
    pdf=models.FileField(upload_to='pdfs',null=True)
    image=models.ImageField(upload_to='image',null=True)


    def __str__(self):
        return self.first_name
    