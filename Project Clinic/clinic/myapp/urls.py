from django.urls import path
from myapp.views import *

urlpatterns=[
    path('',home,name='home'),
    path('doctor_registration',Doctor_registration,name='doctor_registration'),
    path('clinic_registration',Clinic_registration,name='clinic_registration'),
    path('patient_registration',Patient_registration,name='patient_registration'),
    path('login_user',Login_user,name='login_user'),
    path('logout_user',logout_user,name='logout_user'),

    ##--------------clinic dashboard url------------------------------#
    path('clinic_dashboard',Clinic_dashboard,name='clinic_dashboard'),
    path('add_doctor',Add_doctor,name='add_doctor'),
    path('manage_doctor',Manage_doctor,name='manage_doctor'),
    path('delete_doctor',Delete_doctor,name='delete_doctor'),
    path('edit_doctor',Edit_doctor,name='edit_doctor'),
    path('change_status/<id>',Change_status,name='change_status'),

    #_---------------patient url------------------------------------#
    path('patient_dashboard',Patient_dashboard,name='patient_dashboard'),
    path('patient_book_appointment',Patient_book_appointment,name='patient_book_appointment'),
    path('my_appointments',My_appointments,name='my_appointments'),
    path('prescriptions',Prescriptions,name='prescriptions'),
    path('reports',Reports,name='reports'),
    path('patient_profile',Patient_profile,name='patient_profile'),
    path('clinic',All_clinic,name='clinic'),
    path('doctor/',doctor,name='doctor'),
    path('book_appointment',book_appointment,name='book_appointment'),

    #------------------doctor url--------------------------------#
    path('doctor_dashboard',Doctor_dashboard,name='doctor_dashboard'),
    path('doctor_my_appointment',Doctor_my_appointment,name='doctor_my_appointment'),
    path('doctor_my_patient',Doctor_my_patient,name='doctor_my_patient'),
    path('doctor_prescription',Doctor_prescription,name='doctor_prescription'),
    path('doctor_test_hub',Doctor_test_hub,name='doctor_test_hub'),
    path('doctor_reports',Doctor_reports,name='doctor_reports'),
    path('doctor_settings',Doctor_settings,name='doctor_settings'),
    path('accept_appointment/<id>',accept_appointment,name='accept_appointment'),
    path('cancel_appointment/<id>',cancel_appointment,name='cancel_appointment'),
    # path('complete_appointment/<id>',complete_appointment,name='complete_appointment')
    path('add_prescription',add_prescription,name='add_prescription'),
    path('test',All_test,name='test'),
    path('make_report/<tid>',Make_report,name='make_report'),
    path('doctor_password',Doctor_password,name='doctor_password')

    


    
]