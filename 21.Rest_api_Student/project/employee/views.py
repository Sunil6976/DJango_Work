from django.shortcuts import render
from employee.models import *
from rest_framework.response import Response
from rest_framework.decorators import api_view
from employee.serializers import*

# Create your views here.
@api_view(['GET'])
def view_data(request):
    employee=Employee.objects.all()
    ser=EmployeeSerializers(employee,many=True)
    return Response({'data':ser.data})


@api_view(['POST'])
def add_data(request):
    sdata=request.data
    ser=EmployeeSerializers(data=sdata)
    if not ser.is_valid():
        return Response({'errror':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'successfully added'})
    

@api_view(['GET'])
def viewby_id(request,id):
    employee=Employee.objects.get(pk=id)
    ser=EmployeeSerializers(employee)
    return Response({'data':ser.data})


@api_view(['PUT'])
def edit_data(request,id):
    sdata=request.data
    cdata=Employee.objects.get(pk=id)
    ser=EmployeeSerializers(cdata,sdata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'somethong went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'successfully updated'})
    


@api_view(['DELETE'])
def delete_data(request,id):
    employee=Employee.objects.get(pk=id)
    employee.delete()
    return Response({'msg':'successfully deleted'})