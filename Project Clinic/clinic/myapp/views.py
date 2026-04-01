from django.http import JsonResponse
from django.shortcuts import redirect, render
from myapp.models import *
from django.contrib.auth import get_user_model,login,logout,authenticate
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib import messages
from django.views.decorators.cache import never_cache
from django.utils  import timezone
from datetime import date,datetime
from django.utils.timezone import now

# Create your views here.
def home(request):
    return render(request,'home.html')
User=get_user_model()

def Doctor_registration(request):
    clinics=Clinic.objects.all()
    specialities=Specialities.objects.all()
    if request.method=="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        clinic_id=request.POST.get('clinic')
        clinic=Clinic.objects.get(pk=clinic_id)
        dept_id=request.POST.get('speciality')
        speciality=Specialities.objects.get(pk=dept_id)
        licence_no=request.POST.get('licence_no')
        password=request.POST.get('password')
        image=request.FILES.get('image')
        if Doctor.objects.filter(licence_no=licence_no).exists():
            return render(request,'doctor_registration.html',{'err':'Licence already registred'})
        if User.objects.filter(email=email).exists():
            return render(request,'doctor_registration.html',{'error':'email is already taken'})
        user=User.objects.create_user(username=email,first_name=f_name,last_name=l_name,email=email,password=password,role='doctor')
        Doctor.objects.create(user=user,clinic=clinic,age=age,speciality=speciality,licence_no=licence_no,image=image)
        return render(request,'doctor_registration.html',{'msg':'Doctor successfully registered','specialities':specialities,'clinics':clinics})
    return render(request,'doctor_registration.html',{'specialities':specialities,'clinics':clinics})


def Clinic_registration(request):
    if request.method=="POST":
        clinic_name=request.POST.get('clinic_name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        city=request.POST.get('city')
        state=request.POST.get('state')
        pincode=request.POST.get('pincode')
        address=request.POST.get('address')
        registration_no=request.POST.get('registration_no')
        password=request.POST.get('password')
        if Clinic.objects.filter(registration_no=registration_no).exists():
            return render(request,'clinic_registration.html',{'error':'Registration number is Already Given'})
        if User.objects.filter(email=email).exists():
            return render(request,'clinic_registration.html',{'error':'email is already taken'})
        user=User.objects.create_user(username=email,email=email,password=password,role='clinic')
        Clinic.objects.create(user=user,phone=phone,clinic_name=clinic_name,city=city,state=state,pincode=pincode,address=address,registration_no=registration_no)
        return render(request,'clinic_registration.html',{'msg':'clinic registered successfully'})
    return render(request,'clinic_registration.html')

def Patient_registration(request):
    if request.method=="POST":
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        gender=request.POST.get('gender')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        image=request.FILES.get('image')
        password=request.POST.get('password')
        if User.objects.filter(email=email).exists():
            return render(request,'patient_registration.html',{'error':'email is already taken'})
        user=User.objects.create_user(username=email,first_name=f_name,last_name=l_name,email=email,password=password,role='patient')
        Patient.objects.create(user=user,email=email,age=age,gender=gender,phone=phone,address=address,image=image)
        return render(request,'patient_registration.html',{'msg':'patient registered succesfully'})
    return render(request,'patient_registration.html')
    

def Login_user(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user is None:
            return render(request,'login.html')
        else:
            if user.role == 'doctor':
                doctor = Doctor.objects.filter(user=user).first()
                if not doctor:
                    return render(request,'login.html',{'error':'doctor not found'})
                if not doctor.status:
                    return render(request,'login.html',{'error':'your account is deactivated'})
            login(request, user)
        if user.role == 'clinic':
            return redirect('clinic_dashboard')
        elif user.role == 'doctor':
            return redirect('doctor_dashboard')
        elif user.role == 'patient':
            return redirect('patient_dashboard')

    return render(request, 'login.html')

@login_required(login_url='login_user')
def logout_user(request):
    logout(request)
    return redirect('login_user')




#---------------------------WORK ON CLINIC-------------------------------------------------------------------------------
#--------------------------1.Clinic dashboard functionality--------------------------------------------------------------
@never_cache
@login_required(login_url='login_user')
def Clinic_dashboard(request):
    clinic=Clinic.objects.get(user=request.user)
    total_doctor=Doctor.objects.filter(clinic=clinic).count()
    total_patient=Patient.objects.count()
    specialities=Specialities.objects.all()
    all_data={'total_doctor':total_doctor,'total_patient':total_patient,'specialities':specialities}
    return render(request,'clinic_dashboard.html',all_data)

#----------***********common add function of dashbord and manage doctor******************-------#
@never_cache
@login_required(login_url='login_user')
def Add_doctor(request):
    if request.method=="POST":
        clinic=Clinic.objects.get(user=request.user)
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        speciality_id=request.POST.get('speciality')
        speciality=Specialities.objects.get(pk=speciality_id)
        licence_no=request.POST.get('licence_no')
        password=request.POST.get('password')
        image=request.FILES.get('image')
        next_page=request.POST.get('next')  #ye jaha form submit hua vhi pr redirect krega
        if Doctor.objects.filter(licence_no=licence_no).exists():
            return render(request,'clinic_dashboard.html',{'err':'Licence already registred'})
        if User.objects.filter(email=email).exists():
            return render(request,'clinic_dashboard.html',{'error':'email is already taken'})
        user=User.objects.create_user(username=email,first_name=f_name,last_name=l_name,email=email,password=password,role='doctor')
        Doctor.objects.create(user=user,clinic=clinic,age=age,speciality=speciality,licence_no=licence_no,image=image)
        return redirect(next_page)
    return render(request,'clinic_dashboard.html')



#-------------------------2.Manage doctor functionalty------------------------------------------------------------------
@never_cache
@login_required(login_url='login_user')
def Manage_doctor(request):
    if request.user.role != 'clinic':
        return redirect('login_user')
    clinic=Clinic.objects.get(user=request.user)
    doctor=Doctor.objects.filter(clinic=clinic)
    specialities=Specialities.objects.all()
    search=request.GET.get('search')
    status=request.GET.get('status')
    speciality=request.GET.get('speciality')
    if search:
        doctor=doctor.filter(Q(user__first_name__startswith=search) |Q(user__last_name__startswith=search)| Q(user__email__startswith=search))
    if status=='active':
        doctor=doctor.filter(status=True)
    if status=='inactive':
        doctor=doctor.filter(status=False)
    if speciality:
        doctor=doctor.filter(speciality=speciality)
    return render(request,'manage_doctor.html',{'specialities':specialities,'doctor':doctor})

@never_cache
@login_required(login_url='login_user')
def Delete_doctor(request):
    id=request.GET.get('id')
    doctor=Doctor.objects.get(pk=id)
    doctor.delete()
    return redirect('manage_doctor')

@never_cache
@login_required(login_url='login_user')
def Edit_doctor(request):
    if request.method=="POST":
        id=request.POST.get('id')
        f_name=request.POST.get('f_name')
        l_name=request.POST.get('l_name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        speciality_id=request.POST.get('speciality')
        speciality=Specialities.objects.get(pk=speciality_id)
        licence_no=request.POST.get('licence_no')
        password=request.POST.get('password')
        image=request.FILES.get('image')

        doctor=Doctor.objects.get(pk=id)
        doctor.user.first_name=f_name
        doctor.user.last_name=l_name
        doctor.user.email=email
        doctor.user.username=email
        if password:
            doctor.user.set_password(password)
        doctor.user.save()
        if image:
            doctor.image=image
        doctor.age=age
        doctor.speciality=Specialities.objects.get(pk=speciality_id)
        doctor.licence_no=licence_no
        doctor.save()
    return redirect('manage_doctor')


@never_cache
@login_required(login_url='login_user')
def Change_status(request,id):
    doctor=Doctor.objects.get(pk=id)
    doctor.status=not doctor.status
    doctor.user.is_active=doctor.status
    doctor.user.save()
    doctor.save()
    return redirect('manage_doctor')



#****************************WROK ON DOCTOR DASHBOARD******************#
@never_cache
@login_required(login_url='login_user')
def Doctor_dashboard(request):
    doctor=Doctor.objects.get(user=request.user)    #current login doctor
    total_patient=Appointments.objects.filter(doctor=doctor).values('patient').distinct().count()   #appointments se usi doctor ki patient ko nikalega,,duplicate hata kr
    today_appointment=Appointments.objects.filter(doctor=doctor,date=date.today())
    today_appointment_count=today_appointment.count()
    prescription=Prescription.objects.all()
    total_prescriptions=prescription.count()
    tests=Test.objects.all()
    pending_appointment=Appointments.objects.filter(doctor=doctor,status='Pending').count()
    all_data={
        'total_patient':total_patient,
        'today_appointment':today_appointment,
        'today_appointment_count':today_appointment_count,
        'pending_appointment':pending_appointment,
        'total_prescription_count':total_prescriptions,
        'tests':tests 
         }
    return render(request,'doctor_dashboard.html',all_data)

def Doctor_my_appointment(request):
    doctor=Doctor.objects.get(user=request.user)
    appointments=Appointments.objects.filter(doctor=doctor)
    search=request.GET.get('search')
    status=request.GET.get('status')
    date=request.GET.get('date')
    if search:
        appointments=appointments.filter(patient__user__first_name__startswith=search)
    if status:
        appointments=appointments.filter(status=status)
    if date:
        appointments=appointments.filter(date=date)
    tests=Test.objects.all()
    all_data={
        'appointments':appointments,
        'total_appointments':appointments.count(),
        'pending_appointments':appointments.filter(status='Pending').count(),
        'completed_appointments':appointments.filter(status='Completed').count(),
        'cancelled_appointments':appointments.filter(status='Cancelled').count(),
        'tests':tests 
    }
    return render(request,'doctor_appointments.html',all_data)

#*****************************these are the buttons for appointment*****************************************
def accept_appointment(request,id):
    appointment=Appointments.objects.get(id=id)
    appointment.status='Approved'
    appointment.save()
    next_page=request.GET.get('next')
    if next_page:
        return redirect(next_page)
    return redirect('doctor_dashboard')

def cancel_appointment(request,id):
    appointment=Appointments.objects.get(id=id)
    appointment.status='Cancelled'
    appointment.save()
    next_page=request.GET.get('next')
    if next_page:
        return redirect(next_page)
    return redirect('doctor_dashboard')

#***************************************************************************************************************

def add_prescription(request):
    if request.method=="POST":
        appointment_id=request.POST.get('appointment')
        appointment=Appointments.objects.get(pk=appointment_id)
        diagnosis=request.POST.get('diagnosis')
        medicines=request.POST.get('medicines')
        test_ids=request.POST.getlist('test[]')
        advice=request.POST.get('advice')
        next_visit=request.POST.get('next_visit')
        if next_visit=="":
            next_visit=None
        next_page=request.POST.get('next')
        prescription=Prescription.objects.create(doctor=appointment.doctor,patient=appointment.patient,appointment=appointment,diagnosis=diagnosis,medicines=medicines,advice=advice,next_visit=next_visit)
        if test_ids:
            for tid in test_ids:
                PrescriptionTest.objects.create(prescription=prescription,test_id=tid,status="Pending")
        appointment.status="Completed"
        appointment.save()
    return redirect(next_page)

#**********************************************************************************************************
def Doctor_my_patient(request):
    doctor=Doctor.objects.get(user=request.user)
    all_appointments=Appointments.objects.filter(doctor=doctor,status='Completed')
    pid=request.GET.get('pid')
    name=request.GET.get('name')
    gender=request.GET.get('gender')
    appointment = all_appointments
    if pid:
        appointment=appointment.filter(patient__id__startswith=pid)
    if name:
        appointment=appointment.filter(patient__user__first_name__istartswith=name)
    if gender:
        appointment=appointment.filter(patient__gender__iexact=gender)
    today_patient=Appointments.objects.filter(doctor=doctor,status='Completed',date=date.today())
    all_data={'complete_patient':appointment,'total_patients':all_appointments.count(),'today_patient':today_patient.count(),'appointment':appointment}
    return render(request,'doctor_patient.html',all_data)

def Doctor_prescription(request):
    doctor=Doctor.objects.get(user=request.user)
    prescription=Prescription.objects.filter(doctor=doctor)
    patient=request.GET.get('patient')
    filter_date=request.GET.get('date')
    status=request.GET.get('status')
    total_prescription=prescription.count()
    active_prescription=prescription.filter(next_visit__isnull=False).count()
    complete_prescription=prescription.filter(next_visit__isnull=True).count()
    today_prescription=prescription.filter(appointment__date=date.today()).count()
    if patient:
        prescription=prescription.filter(patient__user__first_name__istartswith=patient)
    if filter_date:
        prescription=prescription.filter(appointment__date=filter_date)
    if status=="Active":
        prescription=prescription.exclude(next_visit=None)
    if status=="Completed":
        prescription=prescription.filter(next_visit=None)
    all_data={'prescription':prescription,'total_prescription':total_prescription,'active_prescription':active_prescription,
              'complete_prescription':complete_prescription,'today_prescription':today_prescription}
    return render(request,'doctor_prescriptions.html',all_data)

def Doctor_test_hub(request):
    all_test=Test.objects.all()
    doctor=Doctor.objects.get(user=request.user)
    test=PrescriptionTest.objects.filter(prescription__doctor=doctor)
    search=request.GET.get('search')
    tests=request.GET.get('test')
    status=request.GET.get('status')
    if search:
        test=test.filter(Q(prescription__patient__user__first_name__startswith=search) |Q(prescription__patient__user__last_name__startswith=search))
    if tests:
        test=test.filter(test_id=tests)
    if status:
        test=test.filter(status=status)
    return render(request,'doctor_test_hub.html',{'test':test,'all_test':all_test})

def Doctor_reports(request):
    all_test=Test.objects.all()
    doctor=Doctor.objects.get(user=request.user)
    reports=PrescriptionTest.objects.filter(prescription__doctor=doctor,status='Completed').select_related('prescription','test','prescription__patient')
    total_reports=PrescriptionTest.objects.filter(prescription__doctor=doctor).count()
    pending_reports=PrescriptionTest.objects.filter(prescription__doctor=doctor,status="Pending").count()
    complete_reports=PrescriptionTest.objects.filter(prescription__doctor=doctor,status="Completed").count()
    search = request.GET.get('search')
    tests = request.GET.get('test')
    status = request.GET.get('status')
    # patient search
    if search:
        reports = reports.filter(Q(prescription__patient__user__first_name__icontains=search) |Q(prescription__patient__user__last_name__icontains=search))
    # test filter
    if tests:
        reports = reports.filter(test_id=tests)
    # status filter
    if status:
        reports = reports.filter(status=status)
    context={'total_reports':total_reports,'pending_reports':pending_reports,'completed_reports':complete_reports,'reports':reports,'all_test':all_test}
    return render(request,'doctor_reports.html',context)

@login_required(login_url='login')
def Doctor_settings(request):
    doctor=Doctor.objects.get(user=request.user)
    if request.method=="POST":
        doctor.user.first_name=request.POST.get('first_name')
        doctor.user.last_name=request.POST.get('last_name')
        email=request.POST.get('email')
        doctor.user.email=email
        doctor.user.username=email
        doctor.user.save()
        doctor.age=request.POST.get('age')
        if request.FILES.get('image'):
            doctor.image=request.FILES.get('image')
        doctor.save()
        return redirect('doctor_settings')
    all_data={'doctor':doctor}
    return render(request,'doctor_settings.html',all_data)

@login_required(login_url='login_user')
def Doctor_password(request):
    if request.method=="POST":
        user=request.user
        current_password=request.POST.get('current_password')
        new_password=request.POST.get('new_password')
        confirm_password=request.POST.get('confirm_password')
        if user.check_password(current_password):
            if new_password == confirm_password:
                user.set_password(new_password)
                user.save()
                return redirect('login_user')
            return render(request,'login.html',{'msg':'password change successfully'})
        else:
            return render(request,'login.html',{'error':'old password is incorrect'})
    return render(request,'doctor_password.html')


def All_test(request):
    test=Test.objects.all()
    return JsonResponse({'all_test':list(test.values('id','name'))})

def Make_report(request,tid):
    test=PrescriptionTest.objects.get(id=tid)
    if request.method=="POST":
        data=request.POST.dict()
        data.pop('csrfmiddlewaretoken', None)
        test.report_data=data
        test.status="Completed"
        test.save()
    return redirect('doctor_test_hub')







#*****************************work on patient dashboard*********************#
@never_cache
@login_required(login_url='login_user')
def Patient_dashboard(request):
    patient=Patient.objects.get(user=request.user)
    today=timezone.now().date()     #sirf aaj ki date nikal kr dega
    appointments=Appointments.objects.filter(patient=patient)    #sab appointment nikal rha h 
    upcoming_appointments=appointments.filter(date__gte=today).exclude(status='Completed')    #sari upcoming appointment using date is greater than today or completd status nhi include kr rha h
    complete_appointments=appointments.filter(status="Completed") #only completed hi nikalta h
    active_prescriptions=Prescription.objects.filter(patient=patient)
    recent_prescriptions=Prescription.objects.filter(patient=patient).order_by('-id')[:5]
    recent_reports=PrescriptionTest.objects.filter(prescription__patient=patient).order_by('-prescription__appointment__date')[:5]
    all_data={
        'patient':patient,
        'all_appointments':appointments,
        'upcoming_appointments':upcoming_appointments,
        'complete_appointments':complete_appointments,
        'total_count':appointments.count(),
        'upcoming_count':upcoming_appointments.count(),
        'complete_count':complete_appointments.count(),
        'active_prescriptions_count':active_prescriptions.count(),
        'recent_prescriptions':recent_prescriptions,
        'recent_reports':recent_reports
    }
    return render(request,'patient_dashboard.html',all_data)

def book_appointment(request):
    if request.method=="POST":
        clinic_id=request.POST.get('clinic')
        doctor_id=request.POST.get('doctor')
        appointment_date=request.POST.get('date')
        time=request.POST.get('time')
        symptoms=request.POST.get('symptoms')
        next_page=request.POST.get('next')
        patient=Patient.objects.get(user=request.user)
        
        appointment_date = datetime.strptime(appointment_date, "%Y-%m-%d").date()   #ye date ko string se convert kr rha h
        if appointment_date < date.today():    #checkk kr rj=ha h ki date past date se choti to nhi h
            messages.error(request,'you cannot book past date')
            return redirect('patient_dashboard')
        already_booked=Appointments.objects.filter(doctor_id=doctor_id,date=appointment_date,time=time).exists()
        if already_booked:
            messages.error(request,'slot already booked')
            return redirect(request.POST.get('next'))
        Appointments.objects.create(doctor_id=doctor_id,clinic_id=clinic_id,patient=patient,date=appointment_date,time=time,symptoms=symptoms,status='Pending')
        messages.success(request,'appointment created successfully')
        return redirect(next_page)
    return render(request,'patient_dashboard.html')

def Patient_book_appointment(request):
    return render(request,'book_appointment.html')


def My_appointments(request):
    patient=Patient.objects.get(user=request.user)
    all_appointments=Appointments.objects.filter(patient=patient)
    doctor=request.GET.get('doctor')
    status=request.GET.get('status')
    if doctor:
        all_appointments=all_appointments.filter(doctor__user__first_name__istartswith=doctor)
    if status=='today':
        all_appointments=all_appointments.filter(date=date.today())
    elif status:
        all_appointments=all_appointments.filter(status=status)
    today_count=Appointments.objects.filter(patient=patient,date=date.today()).count()
    total_count=Appointments.objects.filter(patient=patient).count()
    complete_count=Appointments.objects.filter(patient=patient,status='Completed').count()
    approved_count=Appointments.objects.filter(patient=patient,status='Approved').count()
    pending_count=Appointments.objects.filter(patient=patient,status='Pending').count()
    cancell_count=Appointments.objects.filter(patient=patient,status='Cancelled').count()
    all_data={'all_appointments':all_appointments,
              'today_count':today_count,
              'total_count':total_count,
              'complete_count':complete_count,
              'approved_count':approved_count,
              'pending_count':pending_count,
              'cancell_count':cancell_count
              }
    return render(request,'my_appointments.html',all_data)

#*************patient dashboard me doctor ki likhi hui prescription show krwga*******************
def Prescriptions(request):
    patient=Patient.objects.get(user=request.user)
    prescriptions= Prescription.objects.filter(patient=patient)
    return render(request,'prescriptions.html',{'prescriptions':prescriptions})

def Reports(request):
    return render(request,'reports.html')

def Patient_profile(request):
    return render(request,'patient_profile.html')

def All_clinic(request):
    clinics=Clinic.objects.all()
    return JsonResponse({'clinics':list(clinics.values())})

def doctor(request):
    cid=request.GET.get('cid')
    doctor=Doctor.objects.filter(clinic_id=cid)
    return JsonResponse({'doctor':list(doctor.values('id','user__first_name','user__last_name'))})


    