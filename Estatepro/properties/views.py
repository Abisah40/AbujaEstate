from django.shortcuts import render
from rest_framework import generics,status,serializers
from .serializers import PropertiesSerializer
from .models import create_property
from rest_framework.permissions import AllowAny,IsAdminUser
# Create your views here.


class create_new_property(generics.CreateAPIView):
    queryset = create_property.objects.all()
    serializer_class = PropertiesSerializer
    permission_classes = [IsAdminUser]
    


class list_property(generics.ListAPIView):
    queryset = create_property.objects.all()
    serializer_class = PropertiesSerializer
    permission_classes = [AllowAny]

class update_property(generics.UpdateAPIView):
    queryset = create_property.objects.all()
    serializer_class = PropertiesSerializer
    permission_classes = [IsAdminUser]
    http_method_names = ['put']

class delete_property(generics.DestroyAPIView):
    queryset = create_property.objects.all()
    serializer_class = PropertiesSerializer
    permission_classes = [IsAdminUser]