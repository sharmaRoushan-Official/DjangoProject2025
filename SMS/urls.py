from django.urls import path 
from SMS.views import *


urlpatterns = [
    path('payment/',view_student_wise_paymentDetails),
    path('course/',view_course_wise_students),
    path('stufrm/',view_student_frm),
    path('payfrm/',view_paymentdetail_form),
    path('staticex/',view_staticFile_Ex),
    
]
