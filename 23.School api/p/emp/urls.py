from django.urls import path
from emp.views import *

urlpatterns=[
    path('company',CompanyApi.as_view()),
    path('companyupdate/<id>',CompanyUpdateApi.as_view()),

    path('depts',view_dept,name='view'),
    path('depts/<id>',add_dept,name='add'),
    path('deptsupdate/<id>',DeptUpdate.as_view()),
    path('deptsupdate/<cid>/<did>',update_dept,name='update'),

    path('data',view_emp,name='view'),
    path('data/<id>',add_data,name='view'),

    path('dataupdate/<id>',EmpUpdate.as_view()),
    path('dataupdate/<id>/<eid>',update_emp,name='update')
]