from django.shortcuts import render
from django.http import HttpResponse
from .models import User

def registration_view(request):
    return render(request, "register/Form_register.html")
def login_view(request):
    return render(request, "register/From_login.html")