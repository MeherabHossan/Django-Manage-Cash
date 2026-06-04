from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from .forms import *
from django.db.models import Sum

def registerPage(request):

    if request.method == "POST":
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Account Created Successfully")
            return redirect('login')

    form = CreateUserForm()
    context = {
        'form':form,
        'btn':"Register",
        'form_title':"Create New Account",
    }
    return render(request,"baseForm.html",context)

def loginPage(request):

    if request.method == "POST":
        form = AuthForm(request,request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            messages.success(request,"Logged in Successfully")
            return redirect("dashboard")

    form = AuthForm()
    context = {
        'form_title':'Login Here',
        'btn':'Login',
        'form':form
    }
    return render(request,"baseForm.html",context)

def logoutPage(request):
    logout(request)
    return redirect('login')


def dashboardPage(request):
    add_taka = AddCashModel.objects.filter(user=request.user).aggregate(total_sum=Sum('amount'))['total_sum'] or 0
    expense_taka = ExpenseModel.objects.filter(user = request.user).aggregate(total_expense = Sum('amount'))['total_expense'] or 0
    remain = add_taka - expense_taka
    
    context = {
        'total_money': round(add_taka,2),
        'expense_money': round(expense_taka,2),
        'remain': round(remain,2)
    }
    return render(request,'dashboard.html',context)



def profileUpdatePage(request):
    try:
        user_id = ProfileUpdateModel.objects.get(user=request.user)
    except ProfileUpdateModel.DoesNotExist:
        user_id = ProfileUpdateModel.objects.create(user=request.user)

    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, request.FILES, instance=user_id)
        if form.is_valid():
            form.save()
            return redirect('dashboard')

    form = ProfileUpdateForm(instance=user_id)
    context = {
        'profile_form': form
    }

    return render(request, 'profileUpdate.html', context)

def addCashPage(request):

    if request.method == 'POST':
        form = AddCashForm(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.total =  data.amount * data.qnt

            data.user = request.user
            data.save()
            return redirect('listCash')

    title = "Add Cash Form"
    btn= 'Add'
    form = AddCashForm()

    context ={
        'form':form,
        'form_title':title,
        'btn': btn
    }
    return render(request,'addcash.html',context)

def editCashPage(request,id):
    catch_id = AddCashModel.objects.get(id=id)
    if request.method == 'POST':
        form = AddCashForm(request.POST,instance = catch_id)
        if form.is_valid():

            data = form.save(commit=False)
            data.user = request.user
            data.save()
            return redirect('listCash')

    title = "Edit Cash Form"
    btn= 'Edit'
    form = AddCashForm(instance=catch_id)
    
    context ={
        'form':form,
        'form_title':title,
        'btn': btn
    }
    return render(request,'editcash.html',context)

def cashListPage(request):

    data = AddCashModel.objects.filter(user = request.user)

    context = {
        'data':data
    }

    return render(request,'cashList.html',context)


def addExpensePage(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.user = request.user
            data.save()
            return redirect('dashboard')

    form = ExpenseForm()
    context = {
        'form':form,
        'form_title':'Add Expenses',
        'btn':'Add Expense'
    }
    return render(request,'addcash.html',context)