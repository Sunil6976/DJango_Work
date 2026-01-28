from django.urls import path
from myapp.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns=[
    path('',register,name='register'),
    path('form',student,name='form'),
    path('login',login_user,name='login'),
    path('logout',logout_user,name='logout'),
    path('user',user_data,name='user'),
    path('delete',delete_user,name='delete'),
    path('delete_student',delete_student,name='delete_student'),
    path('edit',edit,name='edit')
]

urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)