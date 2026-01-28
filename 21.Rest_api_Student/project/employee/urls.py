from django.urls import path
from employee.views import *

urlpatterns=[
    path('view',view_data,name='view'),
    path('add',add_data,name='add'),
    path('viewbyid/<id>',viewby_id,name='viewby_id'),
    path('edit/<id>',edit_data,name='edit'),
    path('delete/<id>',delete_data,name='delete'),
]