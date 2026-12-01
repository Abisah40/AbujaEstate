from django.contrib import admin
from .models import CustomForm
# Register your models here.

class CustomFormAdmin(admin.ModelAdmin):
    list_display = ('fullname','email','description','phone_number','created_at')
    list_filter = ('fullname','email','phone_number','created_at')
    search_fields = ('fullname','email','phone_number')

admin.site.register(CustomForm,CustomFormAdmin)