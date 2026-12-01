from django.contrib import admin
from .models import create_property

# Register your models here.
admin.site.register(create_property)
# class create_property_admin(admin.ModelAdmin):
#     list_display = ('title','address','bedroom','bedroom_unit',)