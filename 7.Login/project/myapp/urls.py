from django.urls import path
from myapp.views import *

urlpatterns =[
    path('',register,name='register'),
    path('login',login_user,name='login'),
    path('display_admin',display_admin,name='display_admin'),
    path('add',add,name='add'),
    path('display_student',display_student,name='display_student'),
    path('edit',edit,name='edit'),
    path('delete',delete,name='delete'),
    path('logout',logout_user,name='logout'),
  
]