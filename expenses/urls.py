from django.urls import path
from . import views

urlpatterns=[
    path("",views.home),
    path("signup",views.signup),
    path("login",views.login_view),
    path("add-expense",views.add_expense),
    path("delete/<int:expense_id>",views.delete),
    path("edit/<int:expense_id>",views.edit)



]