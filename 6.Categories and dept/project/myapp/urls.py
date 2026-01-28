from django.urls import path
from myapp.views import *

urlpatterns =[
    path('',home,name='home'),
    path('edit',edit,name='edit'),
    path('delete',delete,name='delete')
]