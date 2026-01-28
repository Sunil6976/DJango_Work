from django.shortcuts import render
from myapp.models import *
from django.db.models import Q
from django.http import HttpResponse,JsonResponse
# Create your views here.
def home(request):
    return render(request,'home.html')

def add_student(request):
    if request.method=="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        city=request.POST.get('city')
        Employee.objects.create(first_name=f_name,last_name=l_name,email=email,age=age,city=city)
        return HttpResponse('Employee added')
    

def view_Employee(request):
    emp =Employee.objects.all()
    return JsonResponse({'emp':list(emp.values())})


def get_data(request):
    eid=request.GET.get('eid')
    emp=Employee.objects.filter(pk=eid)
    return JsonResponse({'emp':list(emp.values())})

def update_employee(request):
    if request.method=="POST":
        id=request.POST.get('id')
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        city=request.POST.get('city')

        emp=Employee.objects.get(pk=id)
        emp.first_name=f_name
        emp.last_name=l_name
        emp.email=email
        emp.age=age
        emp.city=city
        emp.save()
        return HttpResponse('Employee updated')
    

def delete_employee(request):
    eid=request.GET.get('eid')
    emp=Employee.objects.get(pk=eid)
    emp.delete()
    return HttpResponse('Employee deleted')


def search_Employee(request):
    value=request.GET.get('value')
    emp=Employee.objects.filter(Q(first_name__startswith=value) |Q(last_name__startswith=value) |Q(email__startswith=value) |Q(age__startswith=value) |Q(city__startswith=value))
    # emp=Employee.objects.filter(first_name__startswith=value) |Employee.objects.filter(last_name__startswith=value) |Employee.objects.filter(email__startswith=value)|Employee.objects.filter(age__startswith=value) |Employee.objects.filter(city__startswith=value)
    return JsonResponse({'emp':list(emp.values())})
