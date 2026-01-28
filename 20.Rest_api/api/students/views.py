from functools import partial
from django.shortcuts import render
from students.models import *
from rest_framework.response import Response
from rest_framework.decorators import api_view
from students.serializers import*
# Create your views here.

@api_view(['GET'])
def view_student(requests):
    student=Student.objects.all()
    ser=StundentSerializers(student,many=True)
    return Response({'data':ser.data})

@api_view(['POST'])
def add_student(request):
    stdata=request.data
    ser=StundentSerializers(data=stdata,partial=True)
    if not ser.is_valid():
        return Response({'error':ser.errors,"message":"something went wrong"})
    else:
        ser.save()
        return Response({'data':ser.data,'message':'successfully inserted'})
    

@api_view(['GET'])
def view_byid(request,id):
    students=Student.objects.get(pk=id)
    ser=StundentSerializers(students)
    return Response({'data':ser.data})


@api_view(['PUT'])
def update_student(request,id):
    stdata=request.data
    cdata=Student.objects.get(pk=id)
    ser=StundentSerializers(cdata,stdata,partial=True)    #partial for requesred only fields not all
    if not ser.is_valid():
        return Response({'error':ser.errors,'message':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'message':'successfully done'})
    

@api_view(['DELETE'])
def delete_student(request,id):
    student=Student.objects.get(pk=id)
    student.delete()
    return Response({'message':'deleted successfully'})

@api_view(['PATCH'])
def patch_student(request,id):
    stdata=request.data
    cdata=Student.objects.get(pk=id)
    ser=StundentSerializers(cdata,stdata,partial=True)    #partial for requesred only fields not all
    if not ser.is_valid():
        return Response({'error':ser.errors,'message':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'message':'successfully done'})