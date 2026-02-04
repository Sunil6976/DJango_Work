from myapp.models import *
from rest_framework import serializers

class UnivercitySerializers(serializers.ModelSerializer):
    class Meta:
        model=Univercity
        fields="__all__"

class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model=School
        fields="__all__"

    def to_representation(self, instance):
        res=super().to_representation(instance)
        res['univercity']=UnivercitySerializers(instance.univercity).data
        return res 

        

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields="__all__"
    
    def to_representation(self, instance):
        res=super().to_representation(instance)
        res['school']=SchoolSerializer(instance.school).data
        return res