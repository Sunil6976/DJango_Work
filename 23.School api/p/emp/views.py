from django.shortcuts import render
from emp.models import *
from emp.serializers import *
from rest_framework.response import Response
from rest_framework.decorators import api_view,APIView,permission_classes
from rest_framework.permissions import IsAuthenticated,IsAdminUser,AllowAny,IsAuthenticatedOrReadOnly
# Create your views here.
class CompanyApi(APIView):
    def get(self,request):
        com=Company.objects.all()
        ser=CompanySerializer(com,many=True)
        return Response({'data':ser.data})
    
    def post(self,request):
        ndata=request.data
        ser=CompanySerializer(data=ndata)
        if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something went wrong'})
        else:
            ser.save()
            return Response({'data':ser.data,'msg':'successfully done'})
        

class CompanyUpdateApi(APIView):
    def get(self,request,id):
        com=Company.objects.get(pk=id)
        ser=CompanySerializer(com)
        return Response({'data':ser.data})
    
    def put(self,request,id):
        ndata=request.data
        cdata=Company.objects.get(pk=id)
        ser=CompanySerializer(cdata,ndata)
        if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something went wrong'})
        else:
            ser.save()
            return Response({'data':ser.data,'msg':'succesfully done'})
        
    def delete(self,request,id):
        com=Company.objects.get(pk=id)
        com.delete()
        return Response({'msg':'successfully deleted'})





@api_view(['GET'])
def view_dept(request):
    dept=Dept.objects.all()
    ser=DeptSerializer(dept,many=True)
    return Response({'data':ser.data})
    
@api_view(['POST'])
def add_dept(request,id):
    ndata=request.data
    ndata.update({'company':id})
    ser=DeptSerializer(data=ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'successfully added'})
    
        
class DeptUpdate(APIView):
    def get(self,request,id):
        dept=Dept.objects.get(pk=id)
        ser=DeptSerializer(dept)
        return Response({'data':ser.data})
    
    def delete(self,request,id):
        dept=Dept.objects.get(pk=id)
        dept.delete()
        return Response({'msg':'succcessfully deleted'})
    
@api_view(['PUT'])  
def update_dept(request,cid,did):
        ndata=request.data
        ndata.update({'company':cid})
        cdata=Dept.objects.get(pk=did)
        ser=DeptSerializer(cdata,ndata)
        if not ser.is_valid():
            return Response({'errror':ser.errors,'msg':'something wrong'})
        else:
            ser.save()
            return Response({'data':ser.data,'msg':'successfuly updated'})
    


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def view_emp(request):
    emp=Employee.objects.all()
    ser=EmpSerializer(emp,many=True)
    return Response({'data':ser.data})

@api_view(['POST'])
def add_data(request,id):
    ndata=request.data
    ndata.update({'dept':id})
    ser=EmpSerializer(data=ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something wrong'})
    else:
        ser.save()
        return Response({'data':ser.data ,'msg':'successfully added'})
    

@api_view(['PUT'])
def update_emp(request,id,eid):            #id for department & eid of employee
    ndata=request.data
    ndata.update({'dept':id})
    cdata=Employee.objects.get(pk=eid)
    ser=EmpSerializer(cdata,ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'successfully updated'})
    


class EmpUpdate(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request,id):
        emp=Employee.objects.get(pk=id)
        ser=EmpSerializer(emp)
        return Response({'data':ser.data})
    
    def delete(self,request,id):
        emp=Employee.objects.get(pk=id)
        emp.delete()
        return Response({'msg':'successfully deleted'})