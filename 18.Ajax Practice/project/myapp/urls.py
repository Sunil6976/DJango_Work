from django.urls import path
from myapp.views import *

urlpatterns=[
    path('',home,name='home'),
    path('register',register,name='register'),
    path('view',view,name='view'),
    path('getbyid',getbyid,name='getbyid'),
    path('edit',edit,name='edit'),
    path('delete',delete,name='delete'),
    path('search' ,search,name='search'),

]