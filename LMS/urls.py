from django.urls import path
# from LMS.views import * 
from .views import *


urlpatterns = [
    path('home/',viewDashboard,name="home"), # http://127.0.0.1:8000/lms/home/ 
    path("register/",viewRegister,name="register"), # http://127.0.0.1:8000/lms/register/
    path('login/',viewLogin, name="login"), # http://127.0.0.1:8000/lms/login/ 
    path('logout/',viewLogout, name="logout"), # http://127.0.0.1:8000/lms/logout/ 
    path('secure1/',viewSecure1,name="secure1"),
    path('secure2/',viewSecure2,name="secure2"),
    path('unsecure1/',viewUnsecure1,name="unsecure1"),
    path('unsecure2/',viewUnsecure2,name="unsecure2"),
]
