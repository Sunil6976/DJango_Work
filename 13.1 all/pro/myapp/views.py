from django.shortcuts import redirect, render
from myapp.models import *
from django.contrib.auth.models import User
from django.contrib.auth import logout,login,authenticate
from django.contrib.auth.decorators import login_required
# Create your views here.

def register(request):
    if request.method=="POST":
        first_name=request.POST.get('f_name')
        last_name=request.POST.get('l_name')
        email=request.POST.get('email')
        username=request.POST.get('username')
        password=request.POST.get('password')
        u=User(first_name=first_name,last_name=last_name,email=email,username=username)
        u.set_password(password)
        u.save()
        return render(request,'register.html',{'success':'registered successfully'})
    return render(request,'register.html')



def login_user(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        u=authenticate(username=username,password=password)
        if u is None:
            return render(request,'login.html',{'err':'wrong username or password'})
        else:
            login(request,u)
            return redirect('form')
    return render(request,'login.html')

@login_required(login_url='login')
def logout_user(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def user_data(request):
    user=User.objects.all()
    return render(request,'user.html',{'user':user})

@login_required(login_url='login')
def delete_user(request):
    id=request.GET.get('id')
    user=User.objects.get(pk=id)
    user.delete()
    return redirect('user')


@login_required(login_url='login')
def student(request):
    country=Country.objects.all()
    student=Student.objects.all()
    if request.method=="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        city=request.POST.get('city')
        age=request.POST.get('age')
        address=request.POST.get('address')
        gender=request.POST.get('gender')
        subject=request.POST.getlist('subject')
        sub=','.join(subject)
        country_id=request.POST.get('country')
        countries=Country.objects.get(pk=country_id)
        image=request.FILES.get('image')
        pdf=request.FILES.get('pdf')
        Student.objects.create(first_name=f_name,last_name=l_name,email=email,city=city,age=age,address=address,
                               gender=gender,subject=sub,country=countries,image=image,pdf=pdf)
        return render(request,'form.html',{'country':country,'student':student,'MSG':'student addded successfully'})
    return render(request,'form.html',{'country':country,'student':student})

def student_data(request):
    student=Student.objects.all()
    return render(request,'form.html',{'student':student})

def delete_student(request):
    sid=request.GET.get('id')
    student=Student.objects.get(pk=sid)
    student.delete()
    return redirect('form')

def edit(request):
    country=Country.objects.all()
    student=Student.objects.all()
    if request.method=="POST":
        id=request.POST.get('id')
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        city=request.POST.get('city')
        age=request.POST.get('age')
        address=request.POST.get('address')
        gender=request.POST.get('gender')
        subject=request.POST.getlist('subject')
        country_id=request.POST.get('country')
        image=request.FILES.get('image')
        pdf=request.FILES.get('pdf')

        stud=Student.objects.get(pk=id)
        stud.first_name=f_name
        stud.last_name=l_name
        stud.email=email
        stud.city=city
        stud.age=age
        stud.address=address
        stud.gender=gender
        stud.subject=','.join(subject)
        stud.country=Country.objects.get(pk=country_id)
        if 'image' in request.FILES:
            stud.image=request.FILES.get('image')
        if 'pdf' in request.FILES:
            stud.pdf=request.FILES.get('pdf')
        stud.save()
        return redirect('form')
        
    
    else:
        id=request.GET.get('id')
        stud=Student.objects.get(pk=id)
        return render(request,'form.html',{'country':country,'student':student,'stud':stud})