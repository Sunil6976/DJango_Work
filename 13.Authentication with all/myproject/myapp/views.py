from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from myapp.models import *
# Create your views here.
def register(request):
    if request.method=="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        username=request.POST.get('username')
        password=request.POST.get('password')
        if User.objects.filter(username=username).exists():
            return render(request,'register.html',{'invalid':'username already exists'})
        u=User(first_name=f_name,last_name=l_name,email=email,username=username)
        u.set_password(password)
        u.save()
        return render(request,'register.html',{'msg':'successfully registered'})
    return render(request,'register.html')


def login_user(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        u=authenticate(username=username,password=password)
        if u is None:
            return render(request,'login.html',{'err':'invalid username or password'})
        else:
            login(request,u)
            return redirect('user_data')
    return render(request,'login.html')

@login_required(login_url='login')
def user_data(request):
    users=User.objects.all()
    return render(request,'user_data.html',{'users':users})


@login_required(login_url='login')
def logout_user(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def Employees(request):
    employee=Employee.objects.all()
    department=Department.objects.all()
    if request.method=="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        salary=request.POST.get('salary')
        city=request.POST.get('city')
        date=request.POST.get('date')
        gender=request.POST.get('gender')
        skill=request.POST.getlist('skill')
        skill_string=','.join(skill)
        dept =request.POST.get('department')
        depart=Department.objects.get(pk=dept)
        address=request.POST.get('address')
        image=request.FILES.get('image')
        pdf=request.FILES.get('pdf')
        Employee.objects.create(first_name=f_name,last_name=l_name,email=email,age=age,salary=salary,city=city,date=date,gender=gender,
                                 skill=skill_string,departments=depart,address=address,image=image,pdf=pdf)
        return render(request,'form.html',{'employee':employee,'department':department})

    return render(request,'form.html',{'employee':employee,'department':department})


@login_required(login_url='login')
def edit(request):
    employee=Employee.objects.all()
    department=Department.objects.all()
    if request.method=="POST":
        id=request.GET.get('id')
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        salary=request.POST.get('salary')
        city=request.POST.get('city')
        date=request.POST.get('date')
        gender=request.POST.get('gender')
        skill=request.POST.getlist('skill')
        dept =request.POST.get('department')
        address=request.POST.get('address')
        image=request.FILES.get('image')
        pdf=request.FILES.get('pdf')

        empl=Employee.objects.get(pk=id)
        empl.first_name=f_name
        empl.last_name=l_name
        empl.email=email
        empl.age=age
        empl.salary=salary
        empl.city=city
        empl.date=date
        empl.gender=gender
        empl.skill=','.join(skill)
        empl.departments=Department.objects.get(pk=dept)
        empl.address=address
        if request.FILES:
            empl.image=image
        if request.FILES:
            empl.pdf=pdf
        empl.save()
        return redirect('Employees')


    
    else:
        id=request.GET.get('id')
        empl=Employee.objects.get(pk=id)
        return render(request,'form.html',{'empl':empl,'employee':employee,'department':department})


@login_required(login_url='login')
def delete(request):
    id=request.GET.get('id')
    empl=Employee.objects.get(pk=id)
    empl.delete()
    return redirect('Employees')
