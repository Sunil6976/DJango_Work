from django.shortcuts import render
from myapp.models import *
from django.http import HttpResponse,JsonResponse
# Create your views here.
def home(request):
    return render(request,'home.html')

def view(request):
    data=request.GET.get('data')
    students=Student.objects.filter(name__startswith=data)
    return JsonResponse({'students':list(students.values())})
   
def country(request):
    countries=Country.objects.all()
    return JsonResponse({'countries' :list(countries.values())})

def state(request):
    cid=request.GET.get('cid')
    states=State.objects.filter(country_id=cid)
    return JsonResponse({'states':list(states.values())})

def city(request):
    sid=request.GET.get('sid')
    cities=City.objects.filter(state_id=sid)
    return JsonResponse({'cities':list(cities.values())})