from django.shortcuts import redirect, render
from myapp.models import *
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
# Create your views here.
def register(request):
    if request.method =="POST":
        first_name =request.POST.get('f_name')
        last_name=request.POST.get('l_name')
        email=request.POST.get('email')
        username=request.POST.get('username')
        password=request.POST.get('password')
        if User.objects.filter(username=username).exists():
            return render(request,'register.html',{'error':'username already exist'})
        else:
            u=User(first_name=first_name,last_name=last_name,email=email,username=username)
            u.set_password(password)
            u.save()
            return render(request,'register.html',{'msg':'successfully registered'})
    return render(request,'register.html')




def login_user(request):
    if request.method =="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        u=authenticate(username=username,password=password)
        if u is None:
            return render(request,'login.html',{'err':'invalid username or password'})
        else:
            login(request,u)
            return redirect('display_admin')
    return render(request,'login.html')




@login_required(login_url='login')
def display_admin(request):
    admin_data= User.objects.all()
    return render(request,'display_admin.html',{'admin_data':admin_data})


@login_required(login_url='login')
def add(request):
    if request.method=="POST":
        id =request.POST.get('id')
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        age=request.POST.get('age')
        city=request.POST.get('city')
        email=request.POST.get('email')
        standard=request.POST.get('standard')
        mobile=request.POST.get('mobile')
        if id:
            stud =Student.objects.get(pk=id)
            stud.first_name=f_name
            stud.last_name=l_name
            stud.age=age
            stud.city=city
            stud.email=email
            stud.standard=standard
            stud.mobile=mobile
            stud.save()
            return redirect('display_student')
        else:
            Student.objects.create(first_name=f_name,last_name=l_name,age=age,city=city,email=email,standard=standard,mobile=mobile)
            return render(request,'add.html',{'success':'successfully added'})
    return render(request,'add.html')
    
    

@login_required(login_url='login')
def edit(request):
    id =request.GET.get('id')
    stud =Student.objects.get(pk=id)
    return render(request,'add.html',{'stud':stud})



@login_required(login_url='login')
def delete(request):
    id =request.GET.get('id')
    stud=Student.objects.get(pk=id)
    stud.delete()
    return redirect('display_student')



@login_required(login_url='login')
def display_student(request):
    student_data =Student.objects.all()
    return render(request,'display_student.html',{'student_data':student_data})

@login_required(login_url='login')
def logout_user(request):
    logout(request)
    return redirect('login')