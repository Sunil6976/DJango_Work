from django.db import models

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=10)
    



class Students(models.Model):
    name=models.CharField(max_length=10)
    age=models.IntegerField()
    email=models.EmailField()
    image=models.ImageField(upload_to='image',null=True,default='test.png')
    gender=models.CharField(null=True)
    course=models.CharField(null=True)
    categories =models.ForeignKey(Category,on_delete=models.CASCADE,null=True)



