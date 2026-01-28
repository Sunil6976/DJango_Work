from django.db import models
from django.core.validators import FileExtensionValidator
# Create your models here.
class Country(models.Model):
    name=models.CharField()

    def __str__(self):
        return self.name

class Student(models.Model):
    first_name=models.CharField()
    last_name=models.CharField()
    email=models.CharField()
    city=models.CharField()
    age=models.CharField()
    address=models.CharField()
    gender=models.CharField(null=True)
    subject=models.CharField(null=True)
    country=models.ForeignKey(Country,on_delete=models.CASCADE,null=True)
    image=models.ImageField(null=True,validators=[FileExtensionValidator(allowed_extensions=['png','jpg','jpeg'])])
    pdf=models.FileField(null=True,validators=[FileExtensionValidator(allowed_extensions=['pdf'])])