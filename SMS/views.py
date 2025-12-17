from django.shortcuts import render
from SMS.models import *
from SMS.forms import StudentForm,PaymentDetailsForm
from django.http import HttpResponse

# Create your views here.


def view_student_wise_paymentDetails(request):
    if request.method == "GET":
        resp = render(request,"SMS/paymentDetails.html")
        return resp
    elif request.method == "POST":
        sid = int(request.POST.get('txtID',0))

        s1 = Student.objects.get(id=sid)

        allp = s1.paymentdetails_set.all()
        # print("ALLP:-----",allp)
        d1 = {'payment':allp,'stu':s1,'sid':sid}
    resp = render(request,"SMS/paymentDetails.html",context=d1)
    return resp



def view_course_wise_students(request):
    allCourse = Course.objects.all()
    d1 = {'AllCourse':allCourse}
    if request.method == "GET":
        
        resp = render(request,"SMS/courseDetails.html",context=d1)
        return resp
    elif request.method == "POST":
        cid = int(request.POST.get('txtcid',0))
        c = Course.objects.get(id=cid)
        d1['cid'] = c.id
        d1['cname'] = c.name
        allstu = c.student.all()
        d1['student'] = allstu

    resp = render(request,'SMS/courseDetails.html',context=d1)
    return resp


# model form
def view_student_frm(request):
    if request.method == "GET":
        frm_unbound = StudentForm()  # unbound means without data.
        d1 = {'form':frm_unbound}
        resp = render(request,"SMS/stufrm.html",context=d1)
        return resp
    elif request.method == "POST":
        frm_bound = StudentForm(request.POST)
        if frm_bound.is_valid():   # Server Side check
            frm_bound.save()
            resp = HttpResponse("<h1>Student Registered Successfully!!</h1>")
            return resp
        else:
            d1 = {'form':frm_unbound}
            resp = render(request,"SMS/stufrm.html",context=d1)
            return resp

def view_paymentdetail_form(request):
    if request.method == "GET":
        frm_unbound = PaymentDetailsForm()
        d1 = {'form':frm_unbound}
        resp = render(request,"SMS/payfrm.html",context=d1)
        return resp
    elif request.method == "POST":
        frm_bound = PaymentDetailsForm(request.POST)
        if frm_bound.is_valid():
            frm_bound.save()
            resp = HttpResponse("<h1>Payment Done Successfully!</h1>")
            return resp
        else:
            d1 = {'form':frm_unbound}
            resp = render(request,"SMS/payfrm.html",context=d1)
            return resp



def view_staticFile_Ex(request):
    resp = render(request,"SMS/staticEx.html")
    return resp
