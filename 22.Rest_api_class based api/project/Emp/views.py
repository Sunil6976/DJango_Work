from django.shortcuts import render
from Emp.models import *
from rest_framework.response import Response
from rest_framework.decorators import api_view,APIView
from Emp.serializer import *
# Create your views here.


class DeptApi(APIView):
    def get(self,request):
        dept=Dept.objects.all()
        ser=EmpSerializer(dept,many=True)
        return Response({"data":ser.data})
    
    def post(self,request):
        data=request.data
        ser=EmpSerializer(data=data)
        if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something wrong'})
        else:
            ser.save()
            return Response({'data':ser.data,'msg':'succesfully added'})
        

class DeptApiUpdate(APIView):
    def get(self,request,id):
        dept=Dept.objects.get(pk=id)
        ser=EmpSerializer(dept)
        return Response({'data':ser.data})
    

    def delete(self,request,id):
        dept=Dept.objects.get(pk=id)
        dept.delete()
        return Response({'msg':'deleted successfully'})
    
    def put(self,request,id):
        sdata=request.data
        dept=Dept.objects.get(pk=id)
        ser=EmpSerializer(dept,sdata)
        if not ser.is_valid():
            return Response({'error':ser.errors,'msg':'something went wrong'})
        else:
            ser.save()
            return Response({'data':ser.data,'msg':'successfully updated'})
        



# employeeee data
@api_view(['POST'])
def add_empl(request,id):
    sdata=request.data
    sdata.update({"dep":id})
    ser=DataSerializer(data=sdata)
    if not ser.is_valid():
        return Response({'error':ser.errors,'msg':'something wrong'})
    else:
        ser.save()
        return Response({'data':ser.data,'msg':'successfully done'})
    

@api_view(['GET'])
def get_empl(request):
    empl=Emp.objects.all()
    ser=DataSerializer(empl,many=True)
    return Response({'data':ser.data})


# @api_view(['GET'])
# def emplby_id(request,id):
#     empl=Emp.objects.get(pk=id)
#     ser =DataSerializer(empl)
#     return Response({'data':ser.data})


# @api_view(['DELETE'])
# def delete_empl(request,id):
#     empl=Emp.objects.get(pk=id)
#     empl.delete()
#     return Response({'msg':'deleted successfully'})


# @api_view(['PUT'])
# def update_empl(request,id):
#     sdata=request.data
#     sdata.update({"dep":id})
#     cdata=Emp.objects.get(pk=id)
#     ser=DataSerializer(cdata,sdata)
#     if not ser.is_valid():
#         return Response({'errror':ser.errors,'msg':'something went wrong'})
#     else:
#         ser.save()
#         return Response({'data':ser.data,'msg':'successfully done'})

class EmpApiUpdate(APIView):
    
    def get(self,request,id):
        empl=Emp.objects.get(pk=id)
        ser =DataSerializer(empl)
        return Response({'data':ser.data})



    def delete(self,request,id):
        empl=Emp.objects.get(pk=id)
        empl.delete()
        return Response({'msg':'deleted successfully'})