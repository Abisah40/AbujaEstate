from django.shortcuts import render
from .models import create_events
from rest_framework.permissions import AllowAny,IsAdminUser,IsAuthenticated
from rest_framework import generics,status,filters
from rest_framework.response import Response
from .serializers import EventSerializer

# from django.db.models import F
# from datetime import datetime
# from AccountAuth.models import User

# Create your views here.
class EventView(generics.ListAPIView):
    queryset = create_events.objects.all()
    serializer_class = EventSerializer
    permission_classes = [AllowAny]

class EventRetrieveView(generics.RetrieveAPIView):
    queryset = create_events.objects.all()
    serializer_class = EventSerializer
    permission_classes = [AllowAny]

    # increment the number of views by 1
    # def retrieve(self, request, *args, **kwargs):
    #     instance = self.get_object()
        
    #     # Safely increment the number of views by 1 {minute} directly in SQL (prevents race conditions)
    #     view_count=create_events.objects.filter(pk=instance.pk).update(view_count=F('view_count') + 1 )
    #     # Refresh instance so the API response includes the updated count
    #     instance.refresh_from_db()
    #     serializer = self.get_serializer(instance)
    #     return Response(serializer.data)


class EventCreate(generics.CreateAPIView):
    queryset = create_events.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class EventUpdate(generics.UpdateAPIView):
    queryset = create_events.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAdminUser]
    http_method_names = ['put']

class EventDelete(generics.DestroyAPIView):
    queryset = create_events.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAdminUser]

    # this enable search filter backend for the entire project
    filter_backends = [filters.SearchFilter]
    search_fields = ['title']
