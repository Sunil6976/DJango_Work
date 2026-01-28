from functools import partial
from django.shortcuts import render
from django.urls import is_valid_path
from rest_framework.response import Response
from rest_framework.decorators import api_view
from api.models import *
from api.serializers import *
# Create your views here.


@api_view(['GET'])
def view_student(request):
    student=Student.objects.all()
    ser=StudentSerializers(student,many=True)
    return Response({'data':ser.data})


@api_view(['POST'])
def add_student(request):
    stdata=request.data
    ser=StudentSerializers(data=stdata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'message':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'message':'successfully done'})
    

@api_view(['GET'])
def view_byid(request,id):
    student=Student.objects.get(pk=id)
    ser=StudentSerializers(student)
    return Response({"data":ser.data})


@api_view(['PUT'])
def update_student(request,id):
    sdata=request.data
    cdata=Student.objects.get(pk=id)
    ser=StudentSerializers(cdata,sdata,partial=True)
    if not ser.is_valid():
        return Response({'error':ser.errors,'message':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'message':'successfull'})
    
@api_view(['DELETE'])
def delete_student(request,id):
    student=Student.objects.get(pk=id)
    student.delete()
    return Response({'message':'successfully deleted'})