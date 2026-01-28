from django.urls import path
from Emp.views import *

urlpatterns=[
    path('depts',DeptApi.as_view()),
    path('depts/<id>',DeptApiUpdate.as_view()),

    path('empl/depts/<id>',add_empl,name='addempl'),
    path('empl',get_empl,name='empl'),
    # path('empl/<id>',emplby_id,name='empl'),
    # path('delete/<id>',delete_empl,name='delete'),
    # path('update/empl/<id>',update_empl,name='update')

    path('emply/<id>',EmpApiUpdate.as_view())
]