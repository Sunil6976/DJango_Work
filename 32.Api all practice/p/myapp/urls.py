from django.urls import path
from myapp.views import *

urlpatterns=[
    path('',home,name='home'),
    path('company',CompanyApi.as_view()),
    path('company/<cid>',CompanyUpdateApi.as_view()),

    path('get_department',view_department,name='get_departments'),
    path('add_department/<cid>',add_department,name='add_department'),

    path('byid_department/<did>',DepartmentUpdateApi.as_view()),
    path('update_department/<cid>/<did>',update_department,name='update_department'),

    path('get_employee',view_Employee,name='get_employee'),
    path('add_employee/<did>',add_Employee,name='add_employee'),
    path('byid_employee/<eid>',EmployeeUpdate.as_view()),
    path('update_employee/<did>/<eid>',update_Employee,name='update_employee')
]