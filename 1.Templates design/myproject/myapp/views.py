from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required

# Create your views here.
def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

@login_required(login_url='login')
def blog(request):
    return render(request,'blog.html')

def contact(request):
    return render(request,'contact.html')

@login_required(login_url='login')
def elements(request):
    return render(request,'elements.html')

@login_required(login_url='login')
def job_details(request):
    return render(request,'job_details.html')

@login_required(login_url='login')
def job_listing(request):
    return render(request,'job_listing.html')

def main(request):
    return render(request,'main.html')

@login_required(login_url='login')
def single_blog(request):
    return render(request,'single-blog.html')


def register(request):
    if request.method =="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email =request.POST.get('email')
        username=request.POST.get('username')
        password=request.POST.get('password')
        if User.objects.filter(username=username).exists():
            return render(request,'register.html',{'err':'username already exist'})
        u=User(first_name=f_name,last_name=l_name,email=email,username=username)
        u.set_password(password)
        u.save()
        return render(request,'index.html')
    return render(request,'register.html')



def user_login(request):
    if request.method=="POST":
        username =request.POST.get("username")
        password=request.POST.get("password")
        u=authenticate(username=username,password=password)
        if u is None:
            return render(request,'login.html',{'er':'invalid username or password'})
        else:
            login(request,u)
            return redirect('index')
    return render(request,'login.html')


@login_required(login_url='index')
def user_logout(request):
    logout(request)
    return redirect('index')