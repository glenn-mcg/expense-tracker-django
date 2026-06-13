from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .forms import SignupForm,AddExpenseForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from .models import Expense
from django.db.models import Sum
@login_required
def home(request):
    expenses=Expense.objects.filter(user=request.user).order_by("-created_at")
    count=Expense.objects.filter(user=request.user).count()
    largest=Expense.objects.filter(user=request.user).order_by("-amount").first()
    latest=Expense.objects.filter(user=request.user).order_by("-created_at").first()
    total=0
    for expense in expenses:
        total+=expense.amount
    category_total=Expense.objects.filter(user=request.user).values("category__name").annotate(total=Sum("amount"))
    print(list(category_total))
    return render(request,'home.html',{'expenses':expenses,'total':total,'category_total':category_total,'count':count,'largest':largest.amount,'latest':latest})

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
@login_required
def add_expense(request):
    if request.method=='POST':
        form=AddExpenseForm(request.POST)
        if form.is_valid():
            expense=form.save(commit=False)
            expense.user=request.user
            expense.save()
            return redirect("/")
    else:
        form=AddExpenseForm()
    
    return render(request,"form.html",{"form":form})
@login_required
def delete(request,expense_id):
    expense=get_object_or_404(Expense,id=expense_id,user=request.user)
    expense.delete()
    return redirect('/')
@login_required
def edit(request,expense_id):
    expense=get_object_or_404(Expense,id=expense_id,user=request.user)
    if request.method=='POST':
        form = AddExpenseForm(request.POST,instance=expense)
        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form=AddExpenseForm(instance=expense)
    return render(request,"form.html",{"form":form})

            





