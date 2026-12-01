from django.db import models
from django.conf import settings
# Create your models here.

class CustomForm(models.Model):
    fullname = models.CharField()
    email = models.CharField(unique=True)
    phone_number = models.CharField(max_length=15)
    description = models.TextField()
    
    #is_active = models.BooleanField(default=True)
        # this will depict the user who created the event instead of the user id  
    #created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,related_name='contact',null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.fullname