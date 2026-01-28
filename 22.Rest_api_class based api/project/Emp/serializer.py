from Emp.models import *
from rest_framework import serializers

class EmpSerializer(serializers.ModelSerializer):
    class Meta:
        model=Dept
        fields="__all__"

class DataSerializer(serializers.ModelSerializer):
    class Meta:
        model=Emp
        fields="__all__"