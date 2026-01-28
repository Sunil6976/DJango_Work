from django.shortcuts import redirect, render
from myapp.models import *

# Create your views here.
def home(request):
    stud =Students.objects.all()
    categories=Category.objects.all()
    if request.method=="POST":
        name=request.POST.get('name')
        age=request.POST.get('age')
        email=request.POST.get('email')
        image=request.FILES.get('image')
        gender=request.POST.get('gender')
        course=request.POST.getlist('course')
        course_string=','.join(course)
        cat =request.POST.get('category')        
        category =Category.objects.get(pk=cat)
        Students.objects.create(name=name,age=age,email=email,image=image,gender=gender,course=course_string,categories=category)
        return render(request,'home.html',{'stud':stud,'msg':'registered successfully','categories':categories})
    return render(request,'home.html',{'stud':stud ,'categories':categories})


def display(request):
    categories=Category.objects.all()
    stud =Students.objects.all()
    return render(request,'home.html',{'stud':stud,'categories':categories})


def edit(request):
    stud =Students.objects.all()
    categories=Category.objects.all()
    if request.method=="POST":
        id =request.POST.get('id')
        name=request.POST.get('name')
        age=request.POST.get('age')
        email=request.POST.get('email')
        image=request.FILES.get('image')
        gender=request.POST.get('gender')
        course =request.POST.getlist('course')
        cat=request.POST.get('category')

        stu=Students.objects.get(pk=id)
        stu.name=name
        stu.age=age
        stu.email=email
        if request.FILES:
            stu.image=image
        stu.gender=gender
        stu.course=','.join(course)
        stu.categories =Category.objects.get(pk=cat)
        stu.save()
        return render(request,'home.html',{'stud':stud,'categories':categories})
        
    
    else:
        id=request.GET.get('id')
        stu =Students.objects.get(pk=id)
        return render(request,'home.html',{'stu':stu,'stud':stud,'categories':categories})
    

def delete(request):
    id = request.GET.get('id')
    stud =Students.objects.get(pk=id)
    stud.delete()
    return redirect('home')