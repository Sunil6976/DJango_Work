from django.urls import path
from myapp.views import *

urlpatterns = [
    path('depts',DeptApi.as_view()),
    path('depts/<id>',DeptApiUpdate.as_view()),
    path('student',get_student,name='student'),
    path('student/<id>',add_student,name='student'),
    path('student/update/<id>',StudentApiUpdate.as_view())
    
]