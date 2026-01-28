from django.shortcuts import redirect, render
from myapp.models import *

# Create your views here.
def register(request):
    if request.method=="POST":
        id=request.POST.get('id')
        name =request.POST.get('name')
        email=request.POST.get('email')
        city=request.POST.get('city')
        username=request.POST.get('username')
        age=request.POST.get('age')
        if id:
            stud =Student.objects.get(pk=id)
            stud.name =name
            stud.email=email
            stud.city=city
            stud.username=username
            stud.age=age
            stud.save()
            return render(request,'register.html')
        else:
            Student.objects.create(name=name,email=email,city=city,username=username,age=age)
            return render(request,'register.html',{'msg':'successfully registered'})
    return render(request,'register.html')


def display(request):
    student=Student.objects.all()
    return render(request,'display.html',{'student':student})


def edit(request):
    id=request.GET.get('id')
    stud =Student.objects.get(pk=id)
    return render(request,'register.html',{'stud':stud})


def delete(request):
    id =request.GET.get('id')
    stud =Student.objects.get(pk=id)
    stud.delete()
    return redirect('display')