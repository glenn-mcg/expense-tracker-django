from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import SignupForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

def home(request):
    return HttpResponse("Welcome")

def signup(request):
    if request.method=="POST":
        form=SignupForm(request.POST)
        if form.is_valid():
            username=form.cleaned_data["username"]
            password=form.cleaned_data["password"]
            User.objects.create_user(username=username,password=password)
            return redirect("/login")
    else:
        form=SignupForm()
    return render(request,"signup.html",{"form":form})

def login_view(request):
    if request.method=="POST":
        form=SignupForm(request.POST)
        if form.is_valid():
            username=form.cleaned_data["username"]
            password=form.cleaned_data["password"]
            user=authenticate(request,username=username,password=password)
            if user is not None:
                login(request,user)
                return redirect("/")
            else:
                return render(request,"login.html",{"form":form,"message":"Invalid credentials"})
    else:
        form=SignupForm()
    return render(request,"login.html",{"form":form})
