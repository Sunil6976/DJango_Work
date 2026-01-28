from django.shortcuts import render
from myapp.models import *
from rest_framework.response import Response
from rest_framework.decorators import api_view,APIView
from myapp.serializers import *
# Create your views here.


class DeptApi(APIView):             #single class for add and get
    def get(self,request):
        dept=Department.objects.all()
        ser=DepartmentSerializers(dept,many=True)
        return Response({'data':ser.data})
    
    def post(self,request):
        sdata=request.data
        ser=DepartmentSerializers(data=sdata)
        if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something wrong'})
        else:
            ser.save()
            return Response({'data':ser.data,'msg':'successfully addded'})
        

class DeptApiUpdate(APIView):           #singlw class for getby id update and delete
    def get(self,request,id):
        dept=Department.objects.get(pk=id)
        ser =DepartmentSerializers(dept)
        return Response({'data':ser.data})
    

    def put(self,request,id):
        sdata=request.data
        cdata=Department.objects.get(pk=id)
        ser=DepartmentSerializers(cdata,sdata)
        if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something wrong'})
        else:
            ser.save()
            return Response({'data':ser.data,'msg':'succesfully updated'})
        
    
    def delete(self,request,id):
        dept=Department.objects.get(pk=id)
        dept.delete()
        return Response({"msg":"deleted successfully"})
    


#student data
@api_view(["GET"])
def get_student(request):
    st=Student.objects.all()
    ser=StudentSerializers(st,many=True)
    return Response({'data':ser.data})
        
@api_view(['POST'])
def add_student(request,id):
    sdata=request.data
    sdata.update({"dept":id})
    ser=StudentSerializers(data=sdata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something went wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'successfuully added'})
    

#class for get by id ,update and delte
class StudentApiUpdate(APIView):
    def get(self,request,id):
        st=Student.objects.get(pk=id)
        ser=StudentSerializers(st)
        return Response({"data":ser.data})
    

    def delete(self,request,id):
        st=Student.objects.get(pk=id)
        st.delete()
        return Response({'msg':'successfully deleted'})
