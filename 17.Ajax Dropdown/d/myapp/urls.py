from django.urls import path
from myapp.views import *

urlpatterns=[
    path('',home,name='home'),
    path('register',register,name='register'),
    path('country',country_data,name='country'),
    path('state',state_data,name='state'),
    path('city',city_data,name='city'),
    path('view',view_data,name='view')
    
]