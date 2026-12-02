from django.shortcuts import render
from rest_framework.serializers import Serializer
from .serializers import BoardMemberSerializer
from rest_framework import generics,filters
from .models import BoardMember
from rest_framework.permissions import AllowAny,IsAdminUser
# Create your views here.


class CreateBoardMember(generics.CreateAPIView):
    queryset = BoardMember.objects.all()
    serializer_class = BoardMemberSerializer
    permission_classes = [IsAdminUser]

class UpdateBoardMember(generics.UpdateAPIView):
    queryset = BoardMember.objects.all()
    serializer_class = BoardMemberSerializer
    permission_classes = [IsAdminUser]
    http_method_names = ['put']

class DeleteBoardMember(generics.DestroyAPIView):
    queryset = BoardMember.objects.all()
    serializer_class = BoardMemberSerializer
    permission_classes = [IsAdminUser]

class ListBoardMember(generics.ListAPIView):
    queryset = BoardMember.objects.all()
    permission_classes = [AllowAny]
    serializer_class = BoardMemberSerializer

    # this enable search filter backend for the entire project
    # filter_backends = [filters.SearchFilter]
    # search_fields = ['position']