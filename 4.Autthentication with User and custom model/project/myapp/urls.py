from django.urls import path
from myapp.views import *

urlpatterns=[
    path('',home,name='home'),
    path('login',user_login,name='login')
]