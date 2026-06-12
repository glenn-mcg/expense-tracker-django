from django import forms
from django.forms import ModelForm
from django.contrib.auth.models import User
from .models import Expense

class SignupForm(forms.Form):
    username=forms.CharField(max_length=20)
    password=forms.CharField(widget=forms.PasswordInput)

class AddExpenseForm(ModelForm):
    class Meta:
        model=Expense
        fields=["category","amount","description"]
        widgets={'description':forms.Textarea(attrs={'class':'form-control','placeholder':"Enter the description here"})}