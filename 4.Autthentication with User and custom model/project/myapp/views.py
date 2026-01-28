from django.shortcuts import render
from django.contrib.auth.models import User

# Create your views here.
def home(request):
    if request.method=="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        username=request.POST.get('username')
        password=request.POST.get('password')
        u=User(first_name=f_name,last_name=l_name,email=email,username=username)
        u.set_password(password)
        u.save()
        return render(request,'home.html',{'success':'registered success'})
    return render(request,'home.html')



def user_login(request):
    return render(request,'login.html')