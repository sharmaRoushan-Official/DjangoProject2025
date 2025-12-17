from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from EMS.models import Employee
from .serialize import EmployeeSerialize,StudentSerialize
from SMS.models import Student


# Create your views here.

# @api_view(http_method_names=['GET'])
# def view_first_api(request):
#     resp = Response(data = "This is My First API")
#     return resp

# @api_view(http_method_names=['GET','POST',"PUT","DELETE"])
# def view_first_api(request):
#     resp = Response(data = "This is My First API")
#     return resp

@api_view(['GET','POST'])
def view_first_api(request):
    resp = Response(data = 'This is My FirstAPI')
    return resp 


@api_view(http_method_names=['GET'])
def view_second_api(request):
    resp = Response(data= "Congratulations this is my second API")
    return resp



@api_view(['GET'])
def view_get_student_by_id(request,eid):
    emp = Employee.objects.get(id=eid)

    # resp = Response(data=emp)
    # return resp
    emp_serialize = EmployeeSerialize(emp).data
    resp = Response(data=emp_serialize)
    return resp

@api_view(http_method_names=["GET"])
def view_get_student_by_idPic(reqeust,sid):
    stu = Student.objects.get(id=sid)
    stu_serialize= StudentSerialize(stu).data
    resp = Response(data=stu_serialize)
    return resp
