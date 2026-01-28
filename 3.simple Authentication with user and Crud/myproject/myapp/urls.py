from django.urls import path
from myapp.views import *

urlpatterns=[
    path('',home,name='home'),
    path('display',display,name='display'),
    path('login',login_user,name='login'),
    path('logout',logout_user,name='logout'),
    path('edit',edit,name='edit'),
    path('delete',delete,name='delete')
]