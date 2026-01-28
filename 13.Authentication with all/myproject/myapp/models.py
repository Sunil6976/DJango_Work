from django.db import models

# Create your models here.
class Department(models.Model):
    name=models.CharField(max_length=10)

    def __str__(self):
        return self.name
    
class Employee(models.Model):
    first_name=models.CharField(max_length=10)
    last_name=models.CharField(max_length=10)
    email=models.EmailField(unique=True)
    age=models.CharField()
    salary=models.FloatField()
    city=models.CharField(max_length=10)
    date=models.DateField()
    gender=models.CharField(max_length=10,null=True)
    skill=models.CharField(max_length=10,null=True)
    departments=models.ForeignKey(Department,on_delete=models.CASCADE,null=True)
    address=models.TextField(max_length=100,null=True)
    image=models.ImageField(upload_to='images',default='test.png',null=True)
    pdf=models.FileField(upload_to='pdfs',null=True,default='pdf.pdf')


    def __str__(self):
        return self.first_name
