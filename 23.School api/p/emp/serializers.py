from emp.models import *
from rest_framework import serializers

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model=Company
        fields="__all__"




class DeptSerializer(serializers.ModelSerializer):
    class Meta:
        model=Dept
        fields="__all__"

    def to_representation(self, instance):
        res= super().to_representation(instance)
        res['company']=CompanySerializer(instance.company).data
        return res




class EmpSerializer(serializers.ModelSerializer):
    class Meta:
        model=Employee
        fields="__all__"

    def to_representation(self, instance):
        resp= super().to_representation(instance)
        resp['dept']=DeptSerializer(instance.dept).data
        return resp

        