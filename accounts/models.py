from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=50,blank=True, null=True)
    role = models.CharField(max_length=50, 
                            choices=(('admin', 'Administrator'),
                                     ('secretary', 'Secretary'), 
                                     ('member', 'member')), 
                                     default='member')  
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    def __str__(self):
        return self.username