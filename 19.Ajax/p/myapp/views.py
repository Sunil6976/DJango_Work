from django.shortcuts import render
from myapp.models import *
from django.http import HttpResponse,JsonResponse
from django.db.models import Q
# Create your views here.
def home(request):
    return render(request,'home.html')

def addstudent(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        city=request.POST.get('city')
        Student.objects.create(name=name,email=email,city=city)
        return HttpResponse("added successfully")
    
def viewstudent(request):
    student=Student.objects.all()
    return JsonResponse({'student':list(student.values())})


def getbyid(request):
    sid=request.GET.get('sid')
    st=Student.objects.filter(pk=sid)
    return JsonResponse({'st':list(st.values())})


def edit(request):
    if request.method=="POST":
        id =request.POST.get('id')
        name=request.POST.get('name')
        email=request.POST.get('email')
        city=request.POST.get('city')

        stud=Student.objects.get(pk=id)
        stud.name=name
        stud.email=email
        stud.city=city
        stud.save()
        return HttpResponse('updated successfully')
    
def search(request):
    value=request.GET.get('value')
    st=Student.objects.filter(Q(name__startswith=value) |Q(email__startswith=value) |Q(city__startswith=value))
    return JsonResponse({'st':list(st.values())})


def delete(request):
    sid=request.GET.get('sid')
    st=Student.objects.get(pk=sid)
    st.delete()
    return HttpResponse('deleted data')
