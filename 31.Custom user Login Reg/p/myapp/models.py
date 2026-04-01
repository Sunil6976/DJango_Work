from django.db import models
from django.contrib.auth.models import AbstractUser
from myapp.manager import *
# Create your models here.
class MakeUser(AbstractUser):
    username = None
    email=models.CharField(unique=True)
    city = models.CharField(max_length=100,null=True) 
    
    USERNAME_FIELD='email'
    REQUIRED_FIELDS=[]
    objects=MakeUserManager()
