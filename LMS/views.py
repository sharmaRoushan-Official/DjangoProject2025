from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse
from django.contrib.auth import authenticate,login,logout
from .decorator import is_CheckLoginOfRegister
from django.contrib.auth.decorators import login_required
from django.contrib import admin

# Create your views here.


def viewDashboard(request):
    resp = render(request,"LMS/dashboard.html")
    return resp 

@is_CheckLoginOfRegister
def viewRegister(request):
    if request.method == "GET":
        frm_unbound = UserCreationForm
        d1 = {'forms':frm_unbound}
        resp = render(request,"LMS/register.html",context=d1)
        return resp
    elif request.method == "POST":
        frm_bound = UserCreationForm(request.POST)
        if frm_bound.is_valid():
            frm_bound.save()
            resp = HttpResponse("<h1>User Created Successfully.</h1>")
            return resp
        
@is_CheckLoginOfRegister
def viewLogin(request):
    if request.method == "GET":
        resp = render(request,'LMS/login.html')
        return resp
    elif request.method == "POST":
        u_name = request.POST.get("txtUserName","NA")
        u_password = request.POST.get("txtPassword","NA")
        # print('userName',u_name,"Password",u_password)

        user = authenticate(request, username=u_name, password = u_password)
        if user is not None:
            login(request,user)
            # resp = HttpResponse("<h1> Login Successfully!! </h1>")
            # return resp
            
            a1 = User.objects.get(id=user.id)
            d1 = {'user':a1}
            resp = render(request,'LMS/dashboard.html',context=d1)
            return resp
        else:
            resp = HttpResponse("<h1> Login Failed!! </h1>")
            return resp
            # resp = render(request,'LMS/login.html')
            # return resp

@login_required(login_url="login")
def viewLogout(request):
    logout(request = request)
    return render(request,"LMS/logout.html")
            

@login_required(login_url="login")
def viewSecure1(request):
    resp = render(request,'LMS/secure1.html')
    return resp



@login_required(login_url='login')
def viewSecure2(request):
    resp = render(request,"LMS/secure2.html")
    return resp


def viewUnsecure1(request):
    resp = render(request,'LMS/unsecure1.html')
    return resp



def viewUnsecure2(request):
    resp = render(request,'LMS/unsecure2.html')
    return resp