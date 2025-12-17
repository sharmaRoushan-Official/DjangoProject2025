from django.urls import path
from .views import *


urlpatterns = [
    path('first/',view_first_api),  # http://127.0.0.1:8000/dempapi/first/
    path('second/',view_second_api), # http://127.0.0.1:8000/demoapi/second/
    path('emp/<int:eid>/',view_get_student_by_id), # http://127.0.0.1:8000/demoapi/emp/
    path("stu/<int:sid>/",view_get_student_by_idPic), # http://127.0.0.1:8000/demoapi/stu/
    
]

