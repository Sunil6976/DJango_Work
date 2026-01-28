from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login ,logout
from django.contrib.auth.decorators import login_required
# Create your views here.
def home(request):
    if request.method=="POST":
        id =request.POST.get('id')
        first_name=request.POST.get('f_name')
        last_name=request.POST.get('l_name')
        email=request.POST.get('email')
        username=request.POST.get('username')
        password=request.POST.get('password')
        if id:
            U=User.objects.get(pk=id)
            U.first_name=first_name
            U.last_name=last_name
            U.email=email
            U.username=username
            U.password=password
            U.save()
            return redirect('display')
        u=User(first_name=first_name,last_name=last_name,email=email,username=username)
        u.set_password(password)
        u.save()
        return render(request,'home.html',{'success':'registration successfully done'})
    return render(request,'home.html')

@login_required(login_url='login')
def display(request):
    user =User.objects.all()
    return render(request,'display.html',{'user':user})


def login_user(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        u=authenticate(username=username,password=password)
        if u is None:
            return render(request,'login.html',{'err':'invalid username or password'})
        else:
            login(request,u)
            return redirect('display')
    return render(request,'login.html')


def logout_user(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def edit(request):
    id=request.GET.get('id')
    U=User.objects.get(pk=id)
    return render(request,'home.html',{'U':U})

def delete(request):
    id=request.GET.get('id')
    U=User.objects.get(pk=id)
    U.delete()
    return redirect('display')