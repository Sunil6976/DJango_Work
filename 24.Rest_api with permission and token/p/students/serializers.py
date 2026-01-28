from students.models import*
from rest_framework import serializers


class StreamSerializer(serializers.ModelSerializer):
    class Meta:
        model=Streame
        fields="__all__"


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model=Course
        fields="__all__"

    def to_representation(self, instance):
        res= super().to_representation(instance)
        res['streame']=StreamSerializer(instance.streame).data
        return res


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields="__all__"

    def to_representation(self, instance):
        res= super().to_representation(instance)
        res['course']=CourseSerializer(instance.course).data
        return res