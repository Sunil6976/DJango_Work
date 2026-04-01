from django.shortcuts import redirect, render
from myapp.models import*
from django.contrib.auth import get_user_model
from django.contrib.auth import login,logout,authenticate
# Create your views here.
User=get_user_model()
def register(request):
    if request.method=="POST":
        id=request.POST.get('id')
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        email=request.POST.get('email')
        city=request.POST.get('city')
        password=request.POST.get('password')
        if id:
            user=User.objects.get(pk=id)
            user.first_name=first_name
            user.last_name=last_name
            user.email=email
            user.city=city
            if password:
                user.set_password(password)
            user.save()
            return render(request,'home.html',{'success':'updated successfully'})

        User.objects.create_user(first_name=first_name,last_name=last_name,email=email,city=city,password=password)
        return render(request,'home.html',{'msg':'registration successfully'})
    return render(request,'home.html')


def login_user(request):
    if request.method=="POST":
        email=request.POST.get('email')
        password=request.POST.get('password')
        a=authenticate(email=email,password=password)
        if a is None:
            return render(request,'login.html',{'msg':'invalid data'})
        else:
            login(request,a)
            return redirect('view')
    return render(request,'login.html')

def view(request):
    user=User.objects.all()
    return render(request,'view.html',{'user':user})


def edit(request):
    id=request.GET.get('id')
    data=User.objects.get(pk=id)
    return render(request,'home.html',{'data':data})

def delete(request):
    id=request.GET.get('id')
    user=User.objects.get(pk=id)
    user.delete()
    return redirect('view')