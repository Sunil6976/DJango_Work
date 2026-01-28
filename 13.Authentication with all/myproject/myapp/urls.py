from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from myapp.views import *

urlpatterns =[
    path('',register,name='register'),
    path('login',login_user,name='login'),
    path('user_data',user_data,name='user_data'),
    path('logout',logout_user,name='logout'),
    path('Employees',Employees,name='Employees'),
    path('edit',edit,name='edit'),
    path('delete',delete,name='delete')
]

urlpatterns+= static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)