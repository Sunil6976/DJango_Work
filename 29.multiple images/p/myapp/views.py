from django.shortcuts import render
from myapp.models import *
# Create your views here.
def index(request):
    if request.method=="POST":
        name=request.POST.get('name')
        pro=Product.objects.create(name=name)
        files=request.FILES.getlist('image')
        for f in files:
            Images.objects.create(product=pro,image=f)
    product=Product.objects.all()
    return render(request,'index.html',{'product':product})

def delete(request):
    product=Product.objects.all()
    id=request.GET.get('id')
    p=Product.objects.get(pk=id)
    p.delete()
    return render(request,'index.html',{'product':product})