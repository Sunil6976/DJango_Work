from asyncio import to_thread
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import razorpay
import requests
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def home(request):
    return render(request,'home.html')


def payment(request):
    amt=int(request.GET.get('amt'))
    client = razorpay.Client(auth=("rzp_test_S9di9WKIsbeZKe", "eGGEuhyKkZ7LJIEAPRKUnynO"))

    data = { "amount": amt*100, "currency": "INR", "receipt": "order_rcptid_11" }
    payment = client.order.create(data=data) 
    return JsonResponse(payment)


def sms(request):
    phone=request.GET.get('phone')
    message=request.GET.get('message')
    url = "https://www.fast2sms.com/dev/bulkV2"

    querystring = {"authorization":"VtcIYPjy8XN0sUDH6bGfmkL7azFrdZAMKB4vegq12TRxn3SoOwwZgbQBW0OD2AKC9xcHjEf7t1RG3ovV","message":message,"language":"english","route":"q","numbers":phone}

    headers = {
        'cache-control': "no-cache"
    }

    response = requests.request("GET", url, headers=headers, params=querystring)

    print(response.text)
    return HttpResponse(response.text)


def send_email(request):
    email_to=request.GET.get('email')
    subject=request.GET.get('subject')
    message=request.GET.get('message')
    context = {}
    try:
        send_mail(subject,message, settings.EMAIL_HOST_USER, [email_to])
        context['result'] = 'Email sent successfully'
    except Exception as e:
        context['result'] = f'Error sending email: {e}'
    
    return render(request,'home.html',context)