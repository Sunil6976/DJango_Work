from django.shortcuts import render
from myapp.models import*
from rest_framework.response import Response
from rest_framework.decorators import api_view,APIView,permission_classes
from rest_framework.permissions import AllowAny,IsAdminUser,IsAuthenticated,IsAuthenticatedOrReadOnly
from myapp.serializers import*

# Create your views here.
def home(request):
    return render(request,'home.html')

class UnivercityApi(APIView):
    def get(self,request):
        univercity=Univercity.objects.all()
        ser=UnivercitySerializers(univercity,many=True)
        return Response({'data':ser.data})
    
    def post(self,request):
        ndata=request.data
        ser=UnivercitySerializers(data=ndata)
        if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something went wrong'})
        else:
            ser.save()
            return Response({'data':ser.data,'msg':'successfully added univercity'})
        
class UnivercityUpdateApi(APIView):
    def get(self,request,uid):
        univercity=Univercity.objects.get(pk=uid)
        ser=UnivercitySerializers(univercity)
        return Response({'data':ser.data})
    
    def put(self,request,uid):
        ndata=request.data
        cdata=Univercity.objects.get(pk=uid)
        ser=UnivercitySerializers(cdata,ndata)
        if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something went wrong'})
        else:
            ser.save()
            return Response({'data':ser.data,'msg':'successfully updated univercity'})
        
    def delete(self,request,uid):
        univercity=Univercity.objects.get(pk=uid)
        univercity.delete()
        return Response({'msg':'univercity deleted succesfully'})
    

# ____________________________________________________________________________________________________________________\
@api_view(['GET'])
def get_school(request):
    school=School.objects.all()
    ser=SchoolSerializer(school,many=True)
    return Response({'data':ser.data})

@api_view(['POST'])
def add_school(request,uid):
    ndata=request.data
    ndata.update({'univercity':uid})
    ser=SchoolSerializer(data=ndata)
    if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'successfully added school'})


class SchoolUpdateApi(APIView):
    permission_classes=[IsAdminUser]
    def get(self,request,sid):
        sid=School.objects.get(pk=sid)
        ser=SchoolSerializer(sid)
        return Response({'data':ser.data})
    
    def delete(self,request,sid):
        sid=School.objects.get(pk=sid)
        sid.delete()
        return Response({'msg':'successfully deleted school'})
        
@api_view(['PUT'])
def update_school(request,uid,sid):
    ndata=request.data
    ndata.update({'univercity':uid})
    cdata=School.objects.get(pk=sid)
    ser=SchoolSerializer(cdata,ndata)
    if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'successfully updates school'})
    
# ---------------------------------------------------------------------------------------------------------------------
@api_view(['POST'])
@permission_classes([AllowAny])
def add_student(request,sid):
    ndata=request.data
    ndata.update({'school':sid})
    ser=StudentSerializer(data=ndata)
    if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'successfully added students'})


@api_view(['GET'])
@permission_classes([IsAdminUser])
def get_student(request):
    st=Student.objects.all()
    ser=StudentSerializer(st,many=True)
    return Response({'data':ser.data})

class StudentUpdateApi(APIView):
    def get(self,request,stid):
        stid=Student.objects.get(pk=stid)
        ser=StudentSerializer(stid)
        return Response({'data':ser.data})
    
    def delete(self,request,stid):
        stid=Student.objects.get(pk=stid)
        stid.delete()
        return Response({'msg':'succcessfully deleted student'})
    
@api_view(['PUT'])
def update_student(request,sid,stid):
    ndata=request.data
    ndata.update({'school':sid})
    cdata=Student.objects.get(pk=stid)
    ser=StudentSerializer(cdata,ndata)
    if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'successfully updated students'})





