
from django.http import HttpResponse
from django.shortcuts import render
from myapp.models import *
from django.http import JsonResponse
# Create your views here.
def home(request):
    return render(request,'home.html')

# def view(request):
#     data=request.GET.get('data')
#     row=""
#     if data =="sports":
#         row+="<ul><li>cricket</li><li>football</li></ul>"
#     elif data=="cosmatic":
#         row+="<ul><li>lipstic</li><li>shampoo</li></ul>"
#     elif data=="food":
#         row+="<ul><li>biskit</li><li>namkeen</li></ul>"
#     else:
#         row+="No data"
#     return HttpResponse({row})

def view(request):
    data=request.GET.get('data')
    products =Product.objects.filter(name__startswith=data)
    return JsonResponse({"products":list(products.values())})


def country(request):
    countries = Country.objects.all()
    return JsonResponse({"countries":list(countries.values())})

def state(request):
    cid=request.GET.get('cid')
    state=State.objects.filter(country_id=cid)
    return JsonResponse({"state":list(state.values())})


def city(request):
    sid=request.GET.get('sid')
    city=City.objects.filter(State_id=sid)
    return JsonResponse({"city":list(city.values())})
    