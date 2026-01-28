from students.models import *
from rest_framework import serializers

class StundentSerializers(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields="__all__"
        # fields=["name"]
        # exclude=['email']