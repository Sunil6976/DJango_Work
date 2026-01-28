from django.shortcuts import redirect, render
from myapp.models import *
# Create your views here.
def home(request):
    student=Student.objects.all()
    department=Department.objects.all()
    if request.method =="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        city=request.POST.get('city')
        gender=request.POST.get('gender')
        course=request.POST.getlist('course')
        course_string=','.join(course)
        pdf=request.FILES.get('pdf')
        image=request.FILES.get('image')
        dept=request.POST.get('department')
        depart =Department.objects.get(pk=dept)
        Student.objects.create(first_name=f_name,last_name=l_name,email=email,city=city,gender=gender,course=course_string,
                               pdf=pdf,image=image,departments=depart)
        return render(request,'home.html',{'student':student,'department':department})

    return render(request,'home.html',{'student':student,'department':department})



def edit(request):
    student=Student.objects.all()
    department=Department.objects.all()
    if request.method =="POST":
        id=request.POST.get('id')
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        city=request.POST.get('city')
        gender=request.POST.get('gender')
        course=request.POST.getlist('course')
        pdf=request.FILES.get('pdf')
        image=request.FILES.get('image')
        dept=request.POST.get('department')

        stud=Student.objects.get(pk=id)
        stud.first_name=f_name
        stud.last_name=l_name
        stud.email=email
        stud.city=city
        stud.gender=gender
        stud.course=','.join(course)
        if request.FILES:
            stud.pdf=pdf
        if request.FILES:
            stud.image=image
        stud.departments=Department.objects.get(pk=dept)
        stud.save()
        return redirect('home')
    
    else:
        id=request.GET.get('id')
        stud=Student.objects.get(pk=id)
        return render(request,'home.html',{'stud':stud,'student':student,'department':department})
    


def delete(request):
    id=request.GET.get('id')
    stud=Student.objects.get(pk=id)
    stud.delete()
    return redirect('home')