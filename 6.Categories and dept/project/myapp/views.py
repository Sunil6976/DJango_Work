from django.shortcuts import redirect, render
from myapp.models import *
# Create your views here.
def home(request):
    pro =Product.objects.all()
    if request.method =="POST":
        name=request.POST.get('name')
        price =request.POST.get('price')
        qty =request.POST.get('qty')
        Product.objects.create(name=name,price=price,qty=qty)
        return render(request,'home.html',{'pro':pro})
    return render(request,'home.html',{'pro':pro})


def edit(request):
    pro =Product.objects.all()
    if request.method =="POST":
        id=request.POST.get('id')
        name=request.POST.get('name')
        price=request.POST.get('price')
        qty=request.POST.get('qty')
        if id:
            pr =Product.objects.get(pk=id)
            pr.name=name
            pr.price=price
            pr.qty=qty
            pr.save()
            return render(request,'home.html',{'pr':pr,'pro':pro})
        Product.objects.create(name=name,price=price,qty=qty)
        return render(request,'home.html',{'pro':pro})
    
    id =request.GET.get('id')
    pr =Product.objects.get(pk=id)
    return render(request,'home.html',{'pr':pr,'pro':pro})



def delete(request):
    id =request.GET.get('id')
    p =Product.objects.get(pk=id)
    p.delete()
    return redirect('home')