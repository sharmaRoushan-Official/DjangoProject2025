from django.urls import path
from EMS.views import *



urlpatterns = [
    # path('home/',viewHello),
    # path('sum/<int:a>/<int:b>/',viewSum),
    # path('home/',viewHome),  # 127.0.0.1:8000/ems/home/
    # path('index/',viewIndex),
    # path('practice/',viewPractice),
    path('insertems/',viewInsertEMS),
    
]
