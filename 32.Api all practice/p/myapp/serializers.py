from myapp.models import *
from rest_framework import serializers

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model=Company
        fields='__all__'

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Department
        fields='__all__'

    def to_representation(self, instance):
        res= super().to_representation(instance)
        res['company']=CompanySerializer(instance.company).data
        return res

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model=Employee
        fields='__all__'

    def to_representation(self, instance):
        res= super().to_representation(instance)
        res['department']=DepartmentSerializer(instance.department).data
        return res
        