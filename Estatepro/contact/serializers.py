from rest_framework import serializers
from .models import CustomForm
#from AccountAuth.models import User
class CustomFormSerializer(serializers.ModelSerializer):

    class Meta:
        model = CustomForm
        fields = ['fullname','email','phone_number','description','created_at','updated_at']
        read_only_fields = ('created_at',)

