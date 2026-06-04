from django.urls import path
from .views import *

urlpatterns = [
    path('register/',registerPage,name='register'),
    path('',loginPage,name='login'),
    path('logout/',logoutPage,name='logout'),
    path('dashboard/',dashboardPage,name='dashboard'),
    path('profile/',profileUpdatePage,name='profile'),
    path('addcash/',addCashPage,name='addCash'),
    path('editCash/<int:id>/',editCashPage,name='editCash'),
    path('listcash/',cashListPage,name='listCash'),
    path('addexpense/',addExpensePage,name='addexpense'),
]
