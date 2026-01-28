from django.shortcuts import redirect, render
from myapp.models import *
# Create your views here.

def home(request):
    Empl =Employee.objects.all()
    if request.method =="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name') 
        email =request.POST.get('email')
        city =request.POST.get('city')
        age = request.POST.get('age')
        dob =request.POST.get('dob')
        dept =request.POST.get('dept')
        job =request.POST.get('job')
        image=request.FILES.get('image')
        gender=request.POST.get('gender')
        skills =request.POST.getlist('skills')
        skills_string= ",".join(skills)
        Employee.objects.create(first_name=f_name,last_name=l_name,email=email,city=city,age=age,dob=dob,dept=dept,job=job,image=image,gender=gender,skills=skills_string)
        return render(request,'home.html',{'msg':'successfully registered','Empl':Empl})
    return render(request,'home.html',{'Empl':Empl})


def edit(request):
    Empl =Employee.objects.all()
    if request.method =="POST":
        id=request.POST.get('id')
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email =request.POST.get('email')
        city =request.POST.get('city')
        age = request.POST.get('age')
        dob =request.POST.get('dob')
        dept =request.POST.get('dept')
        job =request.POST.get('job')
        image=request.FILES.get('image')
        gender=request.POST.get('gender')
        skills=request.POST.getlist('skills')
        

        emp =Employee.objects.get(pk=id)
        emp.first_name=f_name
        emp.last_name=l_name
        emp.email=email
        emp.city=city
        emp.age=age
        emp.dob=dob
        emp.dept=dept
        emp.job=job
        if request.FILES:
            emp.image =image
        emp.gender=gender
        emp.skills=','.join(skills)
        emp.save()
        return render(request,'home.html',{'Empl':Empl,'update':'updated successfully'})

    else:
        id =request.GET.get('id')
        emp =Employee.objects.get(pk=id)
        return render(request,'home.html',{'emp':emp,'Empl':Empl})



def delete(request):
    id = request.GET.get('id')
    em =Employee.objects.get(pk=id)
    em.delete()
    return redirect('home')






def display(request):
    Empl =Employee.objects.all()
    return render(request,'home.html',{'Empl':Empl})