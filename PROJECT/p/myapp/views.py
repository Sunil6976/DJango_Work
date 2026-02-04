from inspect import signature
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from myapp.models import *
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
import razorpay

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
            RegisterInfo.objects.create(user=user)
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
            LoginInfo.objects.create(user=a)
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
    for c in cart:
        sum+=c.total_price()
    return render(request,'cart.html',{'cart':cart,"subtotal":sum})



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
    total=sum-discount
    return render(request,'chackout.html',{'cart':cart,"subtotal":sum,"total":int(total)})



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
    

def payment_function(request):
    amt=int(request.GET.get('amt'))
    client = razorpay.Client(auth=("rzp_test_S9di9WKIsbeZKe", "eGGEuhyKkZ7LJIEAPRKUnynO"))
    data = { "amount": amt*100, "currency": "INR", "receipt": "order_rcptid_11" }
    payment = client.order.create(data=data) 
    return JsonResponse(payment)

# @csrf_exempt
# def save_response(request):
#     if request.method=="POST":
#         user=request.user
#         payment_id=request.POST.get('payment_id')
#         order_id=request.POST.get('order_id')
#         signature=request.POST.get('signature')
#         amount=request.POST.get('amount')

#         PaymentData.objects.create(user=user,
#         razerpay_payment_id=order_id,
#         razerpay_order_id=payment_id,
#         razerpay_signature=signature,
#         amount=amount)
#         return JsonResponse({"status": "saved"})



def account(request):
    user=request.user
    order=Order.objects.filter(user=user)
    return render(request,'account.html',{"order":order})

def address(request):
    if request.method=='POST':
        user=request.user
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        company_name=request.POST.get('company_name')
        address=request.POST.get('address')
        town=request.POST.get('town')
        state=request.POST.get('state')
        country=request.POST.get('country')
        postcode=request.POST.get('postcode')
        email=request.POST.get('email')
        mobile=request.POST.get('mobile')
        order_note=request.POST.get('text')
        addr=Address.objects.create(user=user,first_name=first_name,last_name=last_name,company_name=company_name,address=address,town=town,state=state,
                               country=country,postcode=postcode,email=email,mobile=mobile,order_note=order_note)
        return JsonResponse({'status':'success',"address_id":addr.id})
    

def make_order(request):
    user=request.user
    pay_id=request.GET.get('pay_id')
    order_id=request.GET.get('order_id')
    signature=request.GET.get('signature')
    amount=request.GET.get('amount')
    time = request.GET.get('time')
    address_id=request.GET.get('address_id')
    address=Address.objects.get(pk=address_id)
    cart=AddtoCart.objects.filter(user=user)
    order=Order.objects.create(user=user,pay_id=pay_id,order_id=order_id,signature=signature,amount=amount,time=time,address=address)
    for c in cart:
        OrderDetail.objects.create(user=user,order=order,product=c.product,qty=c.Qty,price=c.product.price)
        c.delete()
    return HttpResponse("order placed successfully")
    

def payment(request):
    user=request.user
    address_id=request.GET.get('address_id')
    address=Address.objects.get(pk=address_id)
    cart=AddtoCart.objects.filter(user=user)
    sum=0
    for c in cart:
        sum+=c.total_price()
    return render(request,'payment.html',{'address_id':address_id,"address":address,'cart':cart,'subtotal':int(sum)})
        


