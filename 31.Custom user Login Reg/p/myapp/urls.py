from django.urls import path
from myapp.views import *

urlpatterns=[
    path('',register,name='register'),
    path('login',login_user,name='login'),
    path('view',view,name='view'),
    path('edit',edit,name='edit'),
    path('delete',delete,name='delete')
]