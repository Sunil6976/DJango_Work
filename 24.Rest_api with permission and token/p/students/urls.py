from django.urls import path
from students.views import *


urlpatterns=[
    #for streame
    path('streame',view_streame,name='view'),
    path('streameadd',add_streame,name='add'),
    path('stream/<id>',StreameUpdate.as_view()),

    #for course
    path('course',view_course,name='view'),
    path('course/<id>',add_course,name='add'),
    path('coursebyid/<cid>',CourseUpdateApi.as_view()),
    path('courseupdate/<id>/<cid>',update_course,name='uppdate'),

    #student
    path('student',get_student,name='get'),
    path('student/<cid>',add_student,name='add'),
    path('studentbyid/<sid>',StudentUpdateApi.as_view()),
    path('studentupdate/<cid>/<sid>',update_student,name='update')
]



