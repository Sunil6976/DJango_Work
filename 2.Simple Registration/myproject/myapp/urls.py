from django.urls import path
from myapp.views import *

urlpatterns =[
    path('',register,name='register'),
    path('display',display,name='display'),
    path('edit',edit,name='edit'),
    path('delete',delete,name='delete')
]