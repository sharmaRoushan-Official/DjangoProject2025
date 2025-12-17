from django.shortcuts import render


def is_CheckLoginOfRegister(func):
    def inner(request):
        if request.user.is_authenticated:
            return render(request,'LMS/dashboard.html')
        else:
            return func(request)
    return inner