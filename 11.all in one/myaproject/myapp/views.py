from django.shortcuts import redirect, render
from myapp.models import *
# Create your views here.
def home(request):
    employee =Employee.objects.all()
    department =Department.objects.all()
    if request.method =="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        city=request.POST.get('city')
        image=request.FILES.get('image')
        gender=request.POST.get('gender')
        skill=request.POST.getlist('skill')
        skill_string=','.join(skill)
        dept=request.POST.get('department')
        depart=Department.objects.get(pk=dept)
        pdf=request.FILES.get('pdf')

       
        Employee.objects.create(first_name=f_name,last_name=l_name,email=email,age=age,city=city,image=image,gender=gender,skill=skill_string,department=depart,pdf=pdf)
        return render(request,'home.html',{'employee':employee,'department':department})
    

    return render(request,'home.html',{'employee':employee,'department':department})



def edit(request):
    employee =Employee.objects.all()
    department =Department.objects.all()
    if request.method =="POST":
        id=request.POST.get('id')
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        city=request.POST.get('city')
        image=request.FILES.get('image')
        gender=request.POST.get('gender')
        skill=request.POST.getlist('skill')
        dept=request.POST.get('department')
        pdf =request.FILES.get('pdf')

        empl=Employee.objects.get(pk=id)
        empl.first_name=f_name
        empl.last_name=l_name
        empl.email=email
        empl.age=age
        empl.city=city
        if request.FILES:
            empl.image=image
        empl.gender=gender
        empl.skill='.'.join(skill)
        empl.department=Department.objects.get(pk=dept)
        if request.FILES:
            empl.pdf=pdf
        empl.save()
        return redirect('home')

    else:
        id =request.GET.get('id')
        empl =Employee.objects.get(pk=id)
        return render(request,'home.html',{'empl':empl,'employee':employee,'department':department})


def delete(request):
    id=request.GET.get('id')
    empl =Employee.objects.get(pk=id)
    empl.delete()
    return redirect('home')
    