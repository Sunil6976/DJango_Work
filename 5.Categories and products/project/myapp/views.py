from django.shortcuts import redirect, render
from myapp.models import *
# Create your views here.
def home(request):
    Emp =Employee.objects.all()
    departments =Department.objects.all()
    if request.method=="POST":
        dept=request.POST.get('dept')
        name=request.POST.get('name')
        email=request.POST.get('email')
        city=request.POST.get('city')
        post=request.POST.get('post')
        department =Department.objects.get(pk=dept)
        Employee.objects.create(name=name,email=email,city=city,post=post,department=department)
        return render(request,'home.html',{'Emp':Emp ,"departments":departments})
    return render(request,'home.html',{'Emp':Emp ,"departments":departments})


def edit(request):
    Emp=Employee.objects.all()
    departments =Department.objects.all()
    if request.method=="POST":
        dept=request.POST.get('dept')
        id =request.POST.get('id')
        name=request.POST.get('name')
        email=request.POST.get('email')
        city=request.POST.get('city')
        post=request.POST.get('post')

        em =Employee.objects.get(pk=id)
        em.department= Department.objects.get(pk=dept)
        em.name =name
        em.email=email
        em.city=city
        em.post=post
        em.save()
        return render(request,'home.html',{'Emp':Emp,"departments":departments})
    else:
        id= request.GET.get('id')
        em =Employee.objects.get(pk=id)
        return render(request,'home.html',{"em":em,"Emp":Emp,"departments":departments})
    

def delete(request):
    id = request.GET.get('id')
    em =Employee.objects.get(pk=id)
    em.delete()
    return redirect('home')