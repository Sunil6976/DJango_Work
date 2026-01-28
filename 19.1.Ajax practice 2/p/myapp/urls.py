from django.urls import path
from myapp.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns=[
    path('',home,name='home'),
    path('add',add_data,name='add'),
    path('view',view_data,name='view'),
    path('getbyid',getby_id,name='getbyid'),
    path('update',update_data,name='update'),
    path('search',search_data,name='search'),
    path('delete',delete_data,name='delete')
]

urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)