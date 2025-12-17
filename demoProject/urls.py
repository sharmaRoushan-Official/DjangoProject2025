"""
URL configuration for demoProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path,include
from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
from django.conf.urls.static import static


def viewHello(request):
    return HttpResponse("<h1>Hello world Flix</h1>")


# sum of two numbers
def viewSum(request,a,b):
    return HttpResponse("<h1>The sum of two number is:"+str(a+b)+"</h1>")

# subtract 
def viewSub(request,x,y):
    return HttpResponse("<h1>The subtract of two numbers is:"+ str(x-y) +"</h1>")



# divide
def viewDivision(request,a,b):
    return HttpResponse("<h1>The Multiplication of two numbers is:"+ str(a/b) +"</h1>")


# multiply
def viewMulti(request,i,j):
    return HttpResponse("<h1>The Multiplication of two Numbers is:"+ str(i*j)+"</h1>")


# modulus
def viewMod(request,a,b):
    return HttpResponse("<h2>The Remainder of the value is:"+ str(a%b) +"</h2>")


# return html page [GET]
# def viewCalc(request):
#     a = int(request.GET.get("txtFirst",0))
#     print(a)
#     b = int(request.GET.get("txtSecond",0))
#     print(b)
#     # c = int(request.GET.get("txtResult",0))
#     # print('a=',a,"b=",b,"c=",c)

#     sum1 = a+b
#     print("Sum of the value:",sum1)
#     d1 = {'a':a,'b':b,'c':sum1}
#     resp=render(request,"calc.html")
#     return resp

def viewCalculator(request):
    a = int(request.POST.get('txtFirst',0))
    # print('--------a--------',a)
    b = int(request.POST.get('txtSecond',0))
    
    if request.method == "GET":
        resp = render(request,'calculator.html')
        return resp
    elif request.method == "POST":
        if 'btnsum' in request.POST:
            c = a+b
            # print("----------sum--------",c)
        elif 'btnsub' in request.POST:
            c = a-b

        elif 'btnmulti' in request.POST:
            c = a*b 
        elif 'btndiv' in request.POST:
            c = a/b 
        elif 'btnrem' in request.POST:
            c = a%b
        elif 'btnexpo' in request.POST:
            c = a**b
        d1 = {'a':a,'b':b,'c':c}
        
    resp = render(request,'calculator.html',context=d1)
    return resp

urlpatterns = [
    path("admin/", admin.site.urls),
    path("home/",viewHello),
    path('sum/<int:a>/<int:b>/',viewSum),
    path('sub/<int:x>/<int:y>/',viewSub),
    path('multi/<int:i>/<int:j>/',viewMulti),
    path('divide/<int:a>/<int:b>/',viewDivision),
    path('modulus/<int:a>/<int:b>/',viewMod),
    # path('calc/',viewCalc),
    path('calculator/',viewCalculator),
    path('ems/',include('EMS.urls')),
    path('sms/',include('SMS.urls')),
    path('lms/',include('LMS.urls')),
    path('demoapi/',include('demoapi.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)