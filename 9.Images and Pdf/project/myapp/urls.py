from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from myapp.views import *

urlpatterns =[
    path('',home,name='home'),
    path('display',display,name='display'),
    path('edit',edit,name='edit'),
    path('delete',delete,name='delete')
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)