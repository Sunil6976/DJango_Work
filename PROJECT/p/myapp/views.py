from inspect import signature
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from myapp.models import *
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
import razorpay
from django.core.mail import send_mail
from django.conf import settings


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
        elif User.objects.filter(email=email).exists():
            return render(request,'register.html',{'err':'Email Already Exists!!'})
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
    address_id=request.GET.get('address_id')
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

        if address_id:
            cust_addr=Address.objects.get(pk=address_id,user=user)
            cust_addr.first_name=first_name
            cust_addr.last_name=last_name
            cust_addr.company_name=company_name
            cust_addr.address=address
            cust_addr.town=town
            cust_addr.state=state
            cust_addr.country=country
            cust_addr.postcode=postcode
            cust_addr.email=email
            cust_addr.mobile=mobile
            cust_addr.order_note=order_note
            cust_addr.save()
            return redirect(request,'payment.html')
        else:
            addr=Address.objects.create(user=user,first_name=first_name,last_name=last_name,company_name=company_name,address=address,town=town,state=state,
                               country=country,postcode=postcode,email=email,mobile=mobile,order_note=order_note)
        return JsonResponse({'status':'success',"address_id":addr.id})
    
    

def make_order(request):
    user=request.user
    pay_id=request.GET.get('pay_id')
    order_id=request.GET.get('order_id')
    receipt_no=request.GET.get('signature')
    amount=request.GET.get('amount')
    time = request.GET.get('time')
    address_id=request.GET.get('address_id')
    address=Address.objects.get(pk=address_id)
    cart=AddtoCart.objects.filter(user=user)
    order=Order.objects.create(user=user,pay_id=pay_id,order_id=order_id,receipt_no=receipt_no,amount=amount,time=time,address=address)
    rows=""
    count=0
    for c in cart:
        OrderDetail.objects.create(user=user,order=order,product=c.product,qty=c.Qty,price=c.product.price)
        rows+=f"<tr><td>{count}</td><td>{ c.product.name }</td><td>₹ { c.product.price }</td><td>{ c.Qty }</td><td>₹ { c.total_price() }</td></tr>"
        c.delete()
        count+=1

    table = f"""
<table width="100%" cellpadding="0" cellspacing="0"
       style="background:#f4f6f8;font-family:Arial,sans-serif;padding:20px;">
    <tr>
        <td align="center">

            <!-- CARD -->
            <table width="720" cellpadding="0" cellspacing="0"
                   style="background:#ffffff;border-radius:8px;overflow:hidden;">

                <!-- HEADER -->
                <tr>
                    <td align="center"
                        style="background:#8bc34a;color:#ffffff;padding:20px;">
                        <h2 style="margin:0;">Fruitables</h2>
                        <p style="margin:5px 0 0;font-size:14px;">
                            Thank you for your order 🎉
                        </p>
                    </td>
                </tr>

                <!-- ORDER SUMMARY -->
                <tr>
                    <td style="padding:20px;">
                        <h3 style="margin:0 0 10px;">Order Summary</h3>

                        <table width="100%" cellpadding="8" cellspacing="0"
                               style="border-collapse:collapse;">
                            <tr style="background:#fff3cd;font-weight:bold;">
                                <td>Pay ID</td>
                                <td>Receipt No.</td>
                                <td>Pay Type</td>
                                <td>Order ID</td>
                            </tr>
                            <tr>
                                <td style="word-break:break-all;">{order.pay_id}</td>
                                <td style="word-break:break-all;">{order.receipt_no}</td>
                                <td>ONLINE</td>
                                <td>{order.order_id}</td>
                            </tr>
                        </table>
                    </td>
                </tr>

                <!-- ADDRESS + TOTAL -->
                <tr>
                    <td style="padding:0 20px 20px;">
                        <table width="100%" cellpadding="8" cellspacing="0"
                               style="border-collapse:collapse;">
                            <tr style="background:#fff3cd;font-weight:bold;">
                                <td>Address</td>
                                <td>Time</td>
                                <td>Status</td>
                                <td>Total Amount</td>
                            </tr>
                            <tr>
                                <td>
                                    {address.first_name} {address.last_name},<br>
                                    {address.company_name},<br>
                                    <a href="mailto:{address.email}"
                                       style="color:#198754;text-decoration:none;">
                                       {address.email}
                                    </a><br>
                                    {address.mobile},<br>
                                    {address.town}, {address.state}, {address.country}<br>
                                    {address.postcode}
                                </td>
                                <td>{order.time}</td>
                                <td>
                                    <span style="
                                        padding:4px 10px;
                                        background:#d1e7dd;
                                        color:#0f5132;
                                        border-radius:12px;
                                        font-size:12px;
                                        font-weight:bold;">
                                        PENDING
                                    </span>
                                </td>
                                <td style="font-size:18px;font-weight:bold;color:#198754;">
                                    ₹ {order.amount}
                                </td>
                            </tr>
                        </table>
                    </td>
                </tr>

                <!-- PRODUCTS -->
                <tr>
                    <td style="padding:0 20px 20px;">
                        <h3 style="margin:0 0 10px;">Products</h3>

                        <table width="100%" cellpadding="8" cellspacing="0"
                               style="border-collapse:collapse;">
                            <tr style="background:#495057;color:#ffffff;">
                                <th align="left">ID</th>
                                <th align="left">Product Name</th>
                                <th align="right">Price</th>
                                <th align="center">Qty</th>
                                <th align="right">SubTotal</th>
                            </tr>

                            {rows}

                        </table>
                    </td>
                </tr>

                <!-- FOOTER -->
                <tr>
                    <td align="center"
                        style="padding:15px;font-size:12px;color:#6c757d;">
                        Need help? Contact us at
                        <a href="mailto:support@fruitables.com"
                           style="color:#6c757d;">
                           support@fruitables.com
                        </a>
                        <br>
                        © 2026 Fruitables. All rights reserved.
                    </td>
                </tr>

            </table>
        </td>
    </tr>
</table>
"""



    try:
        send_mail("Order Confirmation","Your Order Has Placed Successfully",settings.EMAIL_HOST_USER, [user.email],html_message=table)
    except Exception as e:
        print(e)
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
        

def delete_all_order(request):
    user=request.user
    order=Order.objects.filter(user=user)
    order.delete()
    return HttpResponse("data deleted")


def forget_password(request):
    email=request.POST.get('email')
    try:
        user=User.objects.get(email=email)
        send_mail("password recovery",f"http://127.0.0.1:8000/setnewpass?email={email}",settings.EMAIL_HOST_USER, [email])
        return render(request,'forget_password.html',{'msg':'Email Sent Successfully'})
    except Exception as e:
        return render(request,'forget_password.html',{'err':'Something Went Wrong'})
    
def setnewpass(request):
    if request.method=="GET":
        email=request.GET.get('email')
    if request.method=="POST":
        email=request.POST.get('email')
        password=request.POST.get('npass')
        cpassword=request.POST.get('cpass')
        if password != cpassword:
            return render(request,'setnewpass.html',{'err':'password is mismatch'})
        else:
            user=User.objects.filter(email=email).first()
            user.set_password(password)
            user.save()
            return render(request,'setnewpass.html',{'msg':'Password Is created'})
    return render(request,'setnewpass.html',{'email':email})


def edit_bill(request):
    user=request.user
    address_id=request.GET.get('address_id')
    cust_addr=Address.objects.get(pk=address_id,user=user)
    cart_item=AddtoCart.objects.filter(user=request.user)
    sum=0
    for item in cart_item:
        sum+=item.total_price()
    return render(request,'chackout.html',{'cust_addr':cust_addr,'cart_item':cart_item,'subtotal':sum})






# @login_required(login_url='login')
# def checkout(request):
#     c_id=request.GET.get('cid')
#     cart_data=AddtoCart.objects.filter(user=request.user)
#     sum=0
#     discount=0
#     for c in cart:
#         sum+=c.total_price()
#     total=sum-discount
#     return render(request,'chackout.html',{'cart':cart,"subtotal":sum,"total":int(total)})