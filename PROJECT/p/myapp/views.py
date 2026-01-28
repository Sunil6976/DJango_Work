from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from myapp.models import *
from django.http import HttpResponse,JsonResponse
# Create your views here.
def register(request):
    if request.method=="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        username=request.POST.get('username')
        password=request.POST.get('password')
        if User.objects.filter(username=username).exists():
            return render(request,'register.html',{'err':'Username Already Exists!!'})
        else:
            user=User(first_name=f_name,last_name=l_name,email=email,username=username)
            user.set_password(password)
            user.save()
            return render(request,'register.html',{'msg':'Registration Successfully!!'})
    return render(request,'register.html')






def login_user(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        a=authenticate(username=username,password=password)
        if a is None:
            return render(request,'login.html',{'error':'Invalid Credential'})
        else:
            login(request,a)
            return redirect('index')
    return render(request,'login.html')





@login_required(login_url='login')
def logout_user(request):
    logout(request)
    return redirect('index')


        
        
def index(request):
    categories=Category.objects.all()
    products=Products.objects.all()
    return render(request,'index.html',{'categories':categories,'products':products})




def shop(request):
    return  render(request,'shop.html')



def shop_detail(request):
    return render(request,'shop-detail.html')



@login_required(login_url='login')
def cart(request):
    cart=AddtoCart.objects.filter(user=request.user)
    sum=0
    discount=0
    for c in cart:
        sum+=c.total_price()
        discount+=c.discount()
    final_total=sum-discount
    return render(request,'cart.html',{'cart':cart,"subtotal":sum,"discount":discount,"final_total":final_total})



def addtocart(request):
    # 1️⃣ URL se product id uthao
    # 2️⃣ Product ka data lao
    # 3️⃣ Check karo user login hai ya nahi
    # 4️⃣ Agar login nahi → error / login message
    # 5️⃣ Agar login hai:
    #       ✔️ Cart me product already hai?
    #             ➝ qty +1
    #       ❌ Nahi hai?
    #             ➝ naya product add karo
    pid=request.GET.get('pid')
    product=Products.objects.get(pk=pid)
    user=request.user
    if user.is_anonymous:
        return HttpResponse(user)
    else:
        isexist=AddtoCart.objects.filter(user=user,product=product)
        if (len(isexist)>=1):
            isexist[0].Qty = isexist[0].Qty+1
            isexist[0].save()
            return HttpResponse("product added successfully")
        else:
            AddtoCart.objects.create(user=user,product=product,Qty=1)
            return HttpResponse('product added to cart')


def changeqty(request):
    cid=request.GET.get('cid')
    qty=request.GET.get('qty')
    cart=AddtoCart.objects.get(pk=cid)
    if int(qty)<=0:
        cart.delete()
    else:
        cart.Qty=qty
        cart.save()
    return HttpResponse('cart updated')


def deletecart(request):
    cid=request.GET.get('cid')
    cart=AddtoCart.objects.get(pk=cid)
    cart.delete()
    return HttpResponse('are you sure')



@login_required(login_url='login')
def checkout(request):
    cart=AddtoCart.objects.filter(user=request.user)
    sum=0
    discount=0
    for c in cart:
        sum+=c.total_price()
        discount+=c.discount()
    total=sum-discount
    return render(request,'chackout.html',{'cart':cart,"subtotal":sum,"discount":discount,"total":total})



def testimonial(request):
    return render(request,'testimonial.html')



def error_404(request):
    return render(request,'404.html')



def contact(request):
    return render(request,'contact.html')


def getcategories(request):
    categories=Category.objects.all()
    return JsonResponse({'categories':list(categories.values())})



def getproducts(request):
    catid=request.GET.get('catid')
    if int(catid)>0:  
        products=Products.objects.filter(category_id=catid)
        return JsonResponse({'products':list(products.values())})
    else:
        products=Products.objects.all()
        return JsonResponse({'products':list(products.values())})
    

    
def search_product(request):
    value=request.GET.get("value")
    products=Products.objects.filter(name__startswith=value)
    return JsonResponse({'products':list(products.values())})
    