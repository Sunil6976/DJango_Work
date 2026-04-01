from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class CustomUser(AbstractUser):
    ROLE_CHOICES=(
        ('clinic','Clinic'),
        ('doctor','Doctor'),
        ('patient','Patient')
    )
    role=models.CharField(max_length=10,choices=ROLE_CHOICES)


class Clinic(models.Model):
    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    clinic_name=models.CharField(max_length=20)
    phone=models.IntegerField()
    city=models.CharField(max_length=20)
    state=models.CharField(max_length=20)
    pincode=models.CharField(max_length=6)
    address=models.CharField(max_length=30)
    registration_no=models.IntegerField()


class Patient(models.Model):
    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    email=models.EmailField()
    age=models.IntegerField()
    gender=models.CharField(max_length=20)
    phone=models.IntegerField()
    address=models.CharField(max_length=20)
    image=models.FileField(upload_to='media',null=True)
    


class Specialities(models.Model):
    name=models.CharField(max_length=20)

class Doctor(models.Model):
    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    clinic=models.ForeignKey(Clinic,on_delete=models.CASCADE,null=True)
    age=models.CharField(max_length=2)
    speciality=models.ForeignKey(Specialities,on_delete=models.CASCADE,null=True)
    licence_no=models.CharField(max_length=7)
    image=models.FileField(upload_to='media',null=True)
    status=models.BooleanField(default=True)


class Appointments(models.Model):
    STATUS_CHOICES=(
        ('Pending',"Pending"),
        ('Approved','Approved'),
        ('Completed','Completed'),
        ('Cancelled','Cancelled'),
    )
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE)
    clinic=models.ForeignKey(Clinic,on_delete=models.CASCADE)
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE)
    date=models.DateField()
    time=models.TimeField()
    symptoms=models.TextField(null=True)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending')
    created_at=models.DateTimeField(auto_now_add=True)


class Test(models.Model):
    name=models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Prescription(models.Model):
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE)
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE)
    appointment=models.ForeignKey(Appointments,on_delete=models.CASCADE)
    diagnosis=models.TextField()
    medicines=models.TextField()
    advice=models.TextField(null=True)
    next_visit=models.DateField(null=True,blank=True)


class PrescriptionTest(models.Model):
    prescription=models.ForeignKey(Prescription,on_delete=models.CASCADE,related_name='tests')
    test=models.ForeignKey(Test,on_delete=models.CASCADE)
    notes=models.TextField(null=True,blank=True)
    status=models.CharField(max_length=20,choices=[('Pending','Pending'),('Completed','Completed')],default="Pending")
    report_data=models.JSONField(null=True)

    
