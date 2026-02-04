from django.urls import path
from myapp.views import *

urlpatterns=[
    path('',home,name='home'),
    path('payment',payment,name='payment'),
    path('sms',sms,name='sms'),
    path('email',send_email,name='email')
]