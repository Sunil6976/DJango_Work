from django.shortcuts import render
from students.models import *
from rest_framework.response import Response
from rest_framework.decorators import api_view,APIView,permission_classes
from students.serializers import *
from rest_framework.permissions import AllowAny,IsAdminUser,IsAuthenticated,IsAuthenticatedOrReadOnly
from students.permissions import *
# Create your views here.

#streame data
@api_view(['GET'])
@permission_classes([IsAdminUser])
def view_streame(request):
    str=Streame.objects.all()
    ser=StreamSerializer(str,many=True)
    return Response({'data':ser.data})

@api_view(['POST'])
@permission_classes([IsAdminUser])
def add_streame(request):
    ndata=request.data
    ser=StreamSerializer(data=ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'succesfuuly stream add'})
        
class StreameUpdate(APIView):
    permission_classes=[IsAdminUser]
    def get(self,request,id):
           str=Streame.objects.get(pk=id)
           ser=StreamSerializer(str)
           return Response({'data':ser.data})
    
    def put(self,request,id):
        ndata=request.data
        cdata=Streame.objects.get(pk=id)
        ser=StreamSerializer(cdata,ndata)
        if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something went wrong'})
        else:
            ser.save()
            return Response({'data':ser.data,'msg':'successfully stream update'})
        
    def delete(self,request,id):
        str=Streame.objects.get(pk=id)
        str.delete()
        return Response({'msg':'stream succssfuuly deleted'})
    


# Course data
@api_view(['GET'])
@permission_classes([AllowAny])
def view_course(request):
    cr=Course.objects.all()
    ser=CourseSerializer(cr,many=True)
    return Response({'data':ser.data})

@api_view(['POST'])
@permission_classes([IsAdminUser])
def add_course(request,id):
    ndata=request.data
    ndata.update({'streame':id})
    ser=CourseSerializer(data=ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'succeefully added course'})
    
@api_view(['PUT'])
@permission_classes([IsAdminUser])
def update_course(request,id,cid):
    ndata=request.data
    ndata.update({'streame':id})
    cdata=Course.objects.get(pk=cid)
    ser=CourseSerializer(cdata,ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'course updateed successfully'})
    

class CourseUpdateApi(APIView):
    permission_classes=[IsAdminUser]
    def get(self,request,cid):
        cr=Course.objects.get(pk=cid)
        ser=CourseSerializer(cr)
        return Response({'data':ser.data})
    
    def delete(self,request,cid):
        cr=Course.objects.get(pk=cid)
        cr.delete()
        return Response({'msg':'course successfully deleted'})
    

#Student data
@api_view(['GET'])
@permission_classes([IsSuperUser])
def get_student(request):
    st=Student.objects.all()
    ser=StudentSerializer(st,many=True)
    return Response({'data':ser.data})

@api_view(['POST'])
@permission_classes([IsAdminUser])
def add_student(request,cid):
    ndata=request.data
    ndata.update({'course':cid})
    ser=StudentSerializer(data=ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'student added successfully'})
    
@api_view(['PUT'])
@permission_classes([IsAdminUser])
def update_student(request,cid,sid):
    ndata=request.data
    ndata.update({'course':cid})
    cdata=Student.objects.get(pk=sid)
    ser=StudentSerializer(cdata,ndata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'student added successfully'})

    

class StudentUpdateApi(APIView):
    permission_classes=[IsAdminUser]
    def get(self,request,sid):
        st=Student.objects.get(pk=sid)
        ser=StudentSerializer(st)
        return Response({'data':ser.data})
    
    def delete(self,request,sid):
        st=Student.objects.get(pk=sid)
        st.delete()
        return Response({'msg':'student successfully deleted'})
    