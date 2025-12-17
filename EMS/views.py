from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse
from EMS.models import *

# Create your views here.


# def viewHello(request):
#     resp = HttpResponse("<h1>Hello Uday Rasal</h1>")
#     return resp


# def viewSum(request,a,b):
#     resp = HttpResponse("<h1>The sum of two numebrs is:"+str(a+b)+"</h1>")
#     return resp


# def viewHome(request):
#     resp = render(request,"EMS/hello.html")
#     return resp

# 1. Write a program to check number is equal to 100 or not
# def viewIndex(request):
#     d1={'a':99}
#     resp = render(request,"EMS/index.html",context=d1)
#     return resp

# def viewIndex(request):
#     d1 = {'a':2000,'b':1000}
#     resp = render(request,"EMS/index.html",context=d1)
#     return resp

# 2. Write to display the **largest of three numbers** using `{% if %}`, `{% elif %}`, `{% else %}`.

# def viewIndex(request):
#     d1 = {'a':10,'b':15,'c':5}
#     resp = render(request,"EMS/index.html",context=d1)
#     return resp

# def viewIndex(request):
#     d1 = {'text':"I am Learning Django in Python"}
#     resp = render(request,"EMS/index.html",context=d1)
#     return resp


# def viewIndex(request):
#     d1 = {'student':[]}
#     resp = render(request,"EMS/index.html",context=d1)
#     return resp

# def viewIndex(request):
#     d1 = {'a':30}
#     resp = render(request,'EMS/index.html',context=d1)
#     return resp

# def viewIndex(request):
#     d1 = {'a':100,'b':200,'c':300}
#     resp = render(request,'EMS/index.html',context=d1)
#     return resp


# class Employee:
#     def __init__(self):
#         self.name = ""
#         self.age = 0
#         self.address = ""
#         self.mobileNo = ""
#         self.post = ""
#         self.salary = 0

# def get_N_Employee(n):   # n = 10
#     empList = []
#     for i in range(1,n+1):   # n= 1,19
#         emp = Employee()
#         emp.name = "Pawan"+str(i)
#         emp.age = 23+ i 
#         emp.address = "Ashok nagar"+str(i)
#         emp.mobileNo = "46484468464"+str(i)
#         emp.post = "SE"+str(i)
#         emp.salary = 64646464.23+i
#         empList.append(emp)
#     return empList

# def viewIndex(request):
#     if request.method == "GET":  # it display the page only
#         resp = render(request,"EMS/index.html")
#         return resp
#     elif request.method == "POST":  # it takes the data from html and provide to the server to perform opertions
#         empNo = int(request.POST.get("txtNo",0))
#         employees = get_N_Employee(empNo)
#         # for emp in employees:
#         #     print(emp.name, emp.age, emp.address, emp.mobileNo, emp.post, emp.salary)
#         d1 = {'employees':employees, "empNo":empNo}
#         # print("Employee=",employees)
#         resp = render(request,"EMS/index.html",context=d1)
#         return resp
    
# def viewPractice(request):
#     if request.method == "GET":
#         resp = render(request,"EMS/practice.html")
#         return resp
#     if request.method == "POST":
#         num1 = int(request.POST.get("number",0))  # 19
#         table1 = [(i, num1*i) for i in range(1,11)]
#         dict1 = {'table':table1,'num':num1}
#         resp = render(request,"EMS/practice.html",context=dict1)
#         return resp


# def viewPractice(request):
#     if request.method == "GET":
#         resp = render(request,"EMS/practice.html")
#         return resp
#     elif request.method == "POST":
#         num = int(request.POST.get('box1',0))

#         sqr = [(i,i**2) for i in range(1,num+1)]
#         dict1 = {'sqrValue':sqr, "number":num}
#         resp = render(request,"EMS/practice.html",context=dict1)
#         return resp



# def viewPractice(request):
#     if request.method == "GET":
#         resp = render(request,"EMS/practice.html")
#         return resp
#     elif request.method == "POST":
#         num = int(request.POST.get('box1',0))


#         evenNumber = [(i) for i in range(1,num+1) if i%2==0]
#         dict1 = {'evenNumber':evenNumber, "number":num}
#         resp = render(request,"EMS/practice.html",context=dict1)
#         return resp
    



def viewInsertEMS(request):
    if request.method == "GET":
        resp = render(request,"EMS/insertems.html")
        return resp
    elif request.method == "POST":
        if 'btnaddemp' in request.POST:
            emp = Employee()
            emp.name = request.POST.get("txtName",'NA')
            emp.age = request.POST.get("txtAge",0)
            emp.mobileno = request.POST.get("txtMobile","NA")
            emp.address= request.POST.get('txtAddress',"NA")
            emp.save()
            resp = render(request,"EMS/insertSuccess.html")
            return resp
        elif 'btnsearchemp' in request.POST:
            eid = int(request.POST.get('txtId',0))
            emp = Employee.objects.get(id=eid)
            # print("--------------ID-------------",emp)
            d1 = {'emp':emp}
            resp = render(request,'EMS/insertems.html',context=d1)
            return resp 
        elif 'btnupdateemp' in request.POST:
            emp = Employee()
            emp.id = int(request.POST.get('txtId',0))
            if Employee.objects.filter(id=emp.id).exists():
                emp.name = request.POST.get("txtName","NA")
                emp.age = int(request.POST.get("txtAge",0))
                emp.mobileno = request.POST.get("txtMobile","NA")
                emp.address = request.POST.get("txtAddress","NA")
                emp.save()
                resp = render(request,"EMS/updateSucess.html")
                return resp
        elif 'btndeleteemp' in request.POST:
            emp = Employee()
            emp.id = int(request.POST.get("txtId",0))
            Employee.objects.filter(id=emp.id).delete()
            resp = render(request,'EMS/deleteSuccess.html')
            return resp
        elif 'btnshowallemp' in request.POST:
            allemp = Employee.objects.all()
            d1 = {'employees':allemp}
            resp = render(request,"EMS/insertems.html",context=d1)
            return resp

            

            



