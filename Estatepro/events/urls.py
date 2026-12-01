from django.urls import path
from .views import EventCreate,EventView,EventRetrieveView,EventUpdate,EventDelete

urlpatterns = [
    path('create-events/',EventCreate.as_view(), name= 'create-events'),
    path('view-events/',EventView.as_view(), name= 'view-events'),
    path('retrieve-events/<int:pk>/',EventRetrieveView.as_view(), name= 'retrieve-events'),
    path('update-events/<int:pk>/',EventUpdate.as_view(), name= 'update-events'),
    path('delete-events/<int:pk>/',EventDelete.as_view(), name= 'delete-events'),
]