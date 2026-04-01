from xmlrpc.client import ResponseError

from django.shortcuts import render
from myapp.models import *
from myapp.serializers import *
from rest_framework.response import Response
from rest_framework.decorators import permission_classes,api_view
from rest_framework.views import APIView
from rest_framework.permissions import IsAdminUser,IsAuthenticated,AllowAny
# Create your views here.
def home(request):
    return render(request,'home.html')

class CompanyApi(APIView):
    def get(self,request):
        company=Company.objects.all()
        ser=CompanySerializer(company,many=True)
        return Response({'data':ser.data})
    
    def post(self,request):
        ndata=request.data
        ser=CompanySerializer(data=ndata)
        if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'somthing went wrong'})
        else:
            ser.save()
            return Response({'msg':'company added successfully'})
        
class CompanyUpdateApi(APIView):
    def get(self,request,cid):
        data=Company.objects.get(pk=cid)
        ser=CompanySerializer(data)
        return Response({'data':ser.data})
    
    def delete(self,request,cid):
        data=Company.objects.get(pk=cid)
        data.delete()
        return Response({'msg':'deleted company successfully'})
    
    def put(self,request,cid):
        ndata=request.data
        cdata=Company.objects.get(pk=cid)
        ser=CompanySerializer(cdata,ndata)
        if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something went wrong'})
        else:
            ser.save()
            return Response({'msg':'company updated successfully'})
        

#---------------------------------------------------------------------------------------------------------
@api_view(['GET'])
def view_department(request):
    dept=Department.objects.all()
    ser=DepartmentSerializer(dept,many=True)
    return Response({'data':ser.data})

@api_view(['POST'])
def add_department(request,cid):
    ndata=request.data
    ndata.update({'company':cid})
    ser=DepartmentSerializer(data=ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'department addes successfully'})

class DepartmentUpdateApi(APIView):
    def get(self,request,did):
        did=Department.objects.get(pk=did)
        ser=DepartmentSerializer(did)
        return Response({'data':ser.data})
    
    def delete(self,request,did):
        did=Department.objects.get(pk=did)
        did.delete()
        return Response({'msg':'department deleted succesfully'})
    
@api_view(['PUT'])
def update_department(request,cid,did):
    ndata=request.data
    ndata.update({'company':cid})
    cdata=Department.objects.get(pk=did)
    ser=DepartmentSerializer(cdata,ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something went wronng'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'department updated successfully'})
    
#---------------------------------------------------------------------------------------------------------------------
@api_view(['GET'])
def view_Employee(request):
    emp=Employee.objects.all()
    ser=EmployeeSerializer(emp,many=True)
    return Response({'data':ser.data})

@api_view(['POST'])
def add_Employee(request,did):
    ndata=request.data
    ndata.update({'department':did})
    ser=EmployeeSerializer(data=ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'employee added successfully'})
    
class EmployeeUpdate(APIView):
    def get(self,request,eid):
        eid=Employee.objects.get(pk=eid)
        ser=EmployeeSerializer(eid)
        return Response({'data':ser.data})
    
    def delete(self,request,eid):
        eid=Employee.objects.get(pk=eid)
        eid.delete()
        return Response({'msg':'Employee deleted'})

@api_view(['PUT'])
def update_Employee(request,did,eid):
    ndata=request.data
    ndata.update({'department':did})
    cdata=Employee.objects.get(pk=eid)
    ser=EmployeeSerializer(cdata,ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'employee updated successfully'})