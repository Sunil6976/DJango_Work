from django.urls import path
from myapp.views import *

urlpatterns=[
    path('',home,name='home'),
    path('addstudent',add_student,name='addstudent'),
    path('view',view_Employee,name='view'),
    path('getdata',get_data,name='getdata'),
    path('update',update_employee,name='update'),
    path('delete',delete_employee,name='delete'),
    path('search',search_Employee,name='search'),
]
