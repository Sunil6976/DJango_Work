from django.urls import path
from myapp.views import *

urlpatterns =[
    path('',index,name='index'),
    path('about',about,name='about'),
    path('blog',blog,name='blog'),
    path('contact',contact,name='contact'),
    path('elements',elements,name='elements'),
    path('job_details',job_details,name='job_details'),
    path('job_listing',job_listing,name='job_listing'),
    path('main',main,name='main'),
    path('single_blog',single_blog,name='single_blog'),
    path('register',register,name='register'),
    path('login',user_login,name='login'),
    path('logout',user_logout,name='logout')

]