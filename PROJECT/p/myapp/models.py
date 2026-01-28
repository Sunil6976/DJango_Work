from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=20)
    image=models.ImageField(upload_to='cat_img',null=True)

    def __str__(self):
        return self.name
    
class Products(models.Model):
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    name=models.CharField(max_length=10)
    price=models.IntegerField()
    image=models.ImageField(upload_to='pro_img')

    def __str__(self):
        return self.name
    

class AddtoCart(models.Model):
    product=models.ForeignKey(Products,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    Qty=models.IntegerField()

    def total_price(self):
        return self.Qty*self.product.price
    
    def discount(self):
        return self.total_price()/ 100 * 6



    



