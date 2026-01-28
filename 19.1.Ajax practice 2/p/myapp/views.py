from django.shortcuts import render
from myapp.models import *
from django.http import HttpResponse,JsonResponse
# Create your views here.
def home(request):
    return render(request,'home.html')

def add_data(request):
    if request.method=="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        city=request.POST.get('city')
        Student.objects.create(f_name=f_name,l_name=l_name,email=email,city=city)
        return HttpResponse('student succssfully added')
    
def view_data(request):
    students=Student.objects.all()
    return JsonResponse({'students':list(students.values())})

def getby_id(request):
    sid=request.GET.get('sid')
    students=Student.objects.filter(pk=sid)
    return JsonResponse({'students':list(students.values())})


def update_data(request):
    if request.method=="POST":
        id=request.POST.get('id')
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        city=request.POST.get('city')

        stud=Student.objects.get(pk=id)
        stud.f_name=f_name
        stud.l_name=l_name
        stud.email=email
        stud.city=city
        stud.save()
        return HttpResponse('student succssfully updated')
    

def search_data(request):
    value=request.GET.get('value')
    stud=Student.objects.filter(f_name__startswith=value)
    return JsonResponse({'stud':list(stud.values())})



def delete_data(request):
    sid=request.GET.get('sid')
    student=Student.objects.get(pk=sid)
    student.delete()
    return HttpResponse('are you sure')
