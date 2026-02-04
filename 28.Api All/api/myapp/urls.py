from django.urls import path
from myapp.views import *

urlpatterns=[
    path('',home,name='home'),
    path('univercity',UnivercityApi.as_view()),
    path('univercity/<uid>',UnivercityUpdateApi.as_view()),

    path('add_school/<uid>',add_school,name='add_school'),
    path('get_school',get_school,name='get_school'),

    path('updateschool/<sid>',SchoolUpdateApi.as_view()),
    path('updateschool/<uid>/<sid>',update_school,name='update'),

    path('add_student/<sid>',add_student,name='add'),
    path('get_student',get_student,name='get'),

    path('updatestudent/<stid>',StudentUpdateApi.as_view()),
    path('update_student/<sid>/<stid>',update_student,name='update')
    
]

