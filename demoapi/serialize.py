from rest_framework import serializers
from EMS.models import Employee
from SMS.models import Student


class EmployeeSerialize(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = "__all__"

class StudentSerialize(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"

        