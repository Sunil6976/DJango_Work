from django.shortcuts import render
from myapp.models import *
from django.http import HttpResponse,JsonResponse
# Create your views here.
def home(request):
    return render(request,'home.html')

def register(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        country_id=request.POST.get('country_id')
        country=Country.objects.filter(pk=country_id)
        state_id=request.POST.get('state_id')
        state=State.objects.filter(pk=state_id)
        city_id=request.POST.get('city_id')
        city=City.objects.filter(pk=city_id)
        Student.objects.create(name=name,email=email,country=country,state=state,city=city)
        return HttpResponse('registeration succesfull')
    

def country_data(request):
    countries=Country.objects.all()
    return JsonResponse({'countries':list(countries.values())})

def state_data(request):
    country_id=request.GET.get('country_id')
    states=State.objects.filter(country_id=country_id)
    return JsonResponse({'states':list(states.values())})
    
def city_data(request):
    state_id=request.GET.get('state_id')
    cities=City.objects.filter(state_id=state_id)
    return JsonResponse({'cities':list(cities.values())})

def view_data(request):
    students=Student.objects.all()
    return JsonResponse({'students':list(students.values())})
