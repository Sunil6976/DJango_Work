from django.urls import path
from myapp.views import *

urlpatterns=[
    path('',home,name='home'),
    path('addstudent',addstudent,name='addstudent'),
    path('viewstudent',viewstudent,name='viewstudent'),
    path('getbyid',getbyid,name='getbyid'),
    path('edit',edit,name='edit'),
    path('search',search,name='search'),
    path('delete',delete,name='delete'),
]

