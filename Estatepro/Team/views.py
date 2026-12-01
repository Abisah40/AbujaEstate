from django.shortcuts import render
from rest_framework import generics
from .serializers import TeamMemberSerializer
from .models import TeamMember
from rest_framework.permissions import AllowAny,IsAdminUser

# Create your views here.

class ListTeamMember(generics.ListAPIView):
    queryset = TeamMember.objects.all()
    permission_classes = [AllowAny]
    serializer_class = TeamMemberSerializer
    search_fields = ['position']

class CreateTeamMember(generics.CreateAPIView):
    queryset = TeamMember.objects.all()
    permission_classes = [IsAdminUser]
    serializer_class = TeamMemberSerializer
    search_fields = ['position']

class UpdateTeamMember(generics.UpdateAPIView):
    queryset = TeamMember.objects.all()
    permission_classes = [IsAdminUser]
    serializer_class = TeamMemberSerializer
    search_fields = ['position']
    http_method_names = ['put']

class DeleteTeamMember(generics.DestroyAPIView):
    queryset = TeamMember.objects.all()
    permission_classes = [IsAdminUser]
    serializer_class = TeamMemberSerializer
    search_fields = ['position']