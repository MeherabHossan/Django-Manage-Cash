from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(AbstractUser):
    def __str__(self):
        return self.username
    
class ProfileUpdateModel(models.Model):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=250,null=True)
    address = models.CharField(max_length=250,null=True)
    nid = models.CharField(max_length=250,null=True)
    phone = models.CharField(max_length=50,null=True)
    profile = models.ImageField(upload_to='media/profile',null=True)
    

    def __str__(self):
        return self.full_name
    
class AddCashModel(models.Model):
    user = models.ForeignKey(UserModel,on_delete=models.CASCADE)
    amount = models.FloatField(null=True)
    qnt = models.FloatField(null=True)
    sources = models.CharField(max_length=250,null=True)
    total = models.FloatField(null=True)

    date = models.DateField(auto_now=False)

    def __str__(self):
        return self.sources

class ExpenseModel(models.Model):
    user = models.ForeignKey(UserModel,on_delete=models.CASCADE)
    amount = models.FloatField(null=True)
    why = models.CharField(max_length=200,null=True)