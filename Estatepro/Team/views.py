from django.shortcuts import render
from rest_framework import generics,filters
from .serializers import TeamMemberSerializer
from .models import TeamMember
from rest_framework.permissions import AllowAny,IsAdminUser

# Create your views here.

class ListTeamMember(generics.ListAPIView):
    queryset = TeamMember.objects.all()
    permission_classes = [AllowAny]
    serializer_class = TeamMemberSerializer
            # this enable search filter backend for the entire project
    filter_backends = [filters.SearchFilter]
    search_fields = ['title','name','position']

class CreateTeamMember(generics.CreateAPIView):
    queryset = TeamMember.objects.all()
    permission_classes = [IsAdminUser]
    serializer_class = TeamMemberSerializer

class UpdateTeamMember(generics.UpdateAPIView):
    queryset = TeamMember.objects.all()
    permission_classes = [IsAdminUser]
    serializer_class = TeamMemberSerializer
    http_method_names = ['put']


class DeleteTeamMember(generics.DestroyAPIView):
    queryset = TeamMember.objects.all()
    permission_classes = [IsAdminUser]
    serializer_class = TeamMemberSerializer
    