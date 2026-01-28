from django.urls import path
from myapp.views import *

urlpatterns =[
    path('',home,name='home'),
    path('register',register,name='register'),
    path('display',display,name='display'),
    path('delete',delete,name='delete'),
    path('getbyid',getbyid,name='getbyid'),
    path('edit',edit,name='edit'),
    path('search',search,name='search'),
    
]