from django.shortcuts import render
from myapp.views import *
from django.http import HttpResponse,JsonResponse
from myapp.models import *
# Create your views here.
def home(request):
    return render(request,'home.html')

def register(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        city =request.POST.get('city')
        Student.objects.create(name=name,email=email,age=age,city=city)
        return HttpResponse("registerd successfully")
    
def view(request):
    studnet=Student.objects.all()
    return JsonResponse({'student':list(studnet.values())})

def getbyid(request):
    eid = request.GET.get('eid')
    student=Student.objects.filter(pk=eid)
    return JsonResponse({'student':list(student.values())})   


def edit(request):
    if request.method=="POST":
        id=request.POST.get('id')
        name=request.POST.get('name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        city=request.POST.get('city')

        student=Student.objects.get(pk=id)
        student.name=name
        student.email=email
        student.age=age
        student.city=city
        student.save()
        return HttpResponse("updated successfully")
    
def delete(request):
    eid=request.GET.get('eid')
    student=Student.objects.get(pk=eid)
    student.delete()
    return HttpResponse('deleted successfully')


def search(request):
    value=request.GET.get('value')
    student=Student.objects.filter(name__startswith=value)
    return JsonResponse({'student':list(student.values())})
