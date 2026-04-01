from django.db import models
from myapp.manager import*
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    email=models.CharField(unique=True)
    password=models.CharField(max_length=10)

    USERNAME_FIELD='email'
    REQUIRED_FIELDS=[]
    objects=CustomUserManager()
