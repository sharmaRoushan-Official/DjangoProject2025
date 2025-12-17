from django.contrib import admin
from SMS.models import Student
from EMS.models import Customer

# Register your models here.


# admin.site.register(Student)   # it display the name of student only. Because when you create model you pass (__str__) only.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display=['name','age','mobileno']

# admin.site.register(Customer)


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display=['name','age','mobileno','salary']

