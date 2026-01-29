from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import razorpay
# Create your views here.
def home(request):
    return render(request,'home.html')

def payment(request):
    amt=int(request.GET.get('amt'))
    client = razorpay.Client(auth=("rzp_test_S9di9WKIsbeZKe", "eGGEuhyKkZ7LJIEAPRKUnynO"))

    data = { "amount": amt*100, "currency": "INR", "receipt": "order_rcptid_11" }
    payment = client.order.create(data=data) #// Amount is in currency subunits.
    return JsonResponse(payment)