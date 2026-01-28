from myapp.models import *
from rest_framework import serializers

class DepartmentSerializers(serializers.ModelSerializer):
    class Meta:
        model=Department
        fields="__all__"


class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields="__all__"