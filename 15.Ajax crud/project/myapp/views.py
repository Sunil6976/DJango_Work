from django.shortcuts import render
from myapp.models import *
from django.db.models import Q
from django.http import JsonResponse,HttpResponse

# Create your views here.
def home(request):
    return render(request,'home.html')

def register(request):
    if request.method=="POST":
        name=request.POST.get('name')
        age=request.POST.get('age')
        email=request.POST.get('email')
        city=request.POST.get('city')
        image=request.FILES.get('image')
        Student.objects.create(name=name,age=age,email=email,city=city,image=image)
        return HttpResponse('registration successfully done')
    


def display(request):
    student=Student.objects.all()
    return JsonResponse({'student':list(student.values())})



def delete(request):
    sid =request.GET.get('sid')
    student=Student.objects.get(pk=sid)
    student.delete()
    return HttpResponse("are you sure")


def getbyid(request):
    sid =request.GET.get('sid')
    student=Student.objects.filter(pk=sid)
    return JsonResponse({'student':list(student.values())})


def edit(request):
    if request.method=="POST":
        id=request.POST.get('id')
        name=request.POST.get('name')
        age=request.POST.get('age')
        email=request.POST.get('email')
        city=request.POST.get('city')

        student=Student.objects.get(pk=id)
        student.name=name
        student.age=age
        student.email=email
        student.city=city
        student.save()
        return HttpResponse('updated successfully')
    

def search(request):
    value=request.GET.get('value')
    # st=Student.objects.filter(name__startswith=value) |Student.objects.filter(age__startswith=value) |Student.objects.filter(email__startswith=value) |Student.objects.filter(city__startswith=value)
    st =Student.objects.filter(Q(name__startswith=value)|Q(age__startswith=value)|Q(email__startswith=value)|Q(city__startswith=value))
    return JsonResponse({'st':list(st.values())})
