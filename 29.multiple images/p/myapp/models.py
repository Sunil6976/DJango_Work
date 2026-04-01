from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField()

class Images(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE ,related_name='product')
    image=models.ImageField(upload_to='image',null=True)