from django.urls import path
from myapp.views import *

urlpatterns =[
    path('',home,name='home'),
    path('view',view,name='view'),
    path('country',country,name='country'),
    path('state',state,name='state'),
    path('city',city,name='city')
]