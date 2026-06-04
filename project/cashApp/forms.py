from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm

class CreateUserForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields = ['username','email','password1','password2']

class AuthForm(AuthenticationForm):
    class Meta:
        model = UserModel
        fields = ['username','password1']


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = ExpenseModel
        fields = '__all__'

class AddCashForm(forms.ModelForm):
    class Meta:
        model = AddCashModel
        fields = '__all__'

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = ProfileUpdateModel
        fields = '__all__'