from django.urls import path
from .views import create_new_property,list_property,update_property,delete_property

urlpatterns = [
    path('new-property/',create_new_property.as_view(),name='new-property'),
    path('list-property/',list_property.as_view(),name='list-property'),
    path('update-property/<int:pk>/',update_property.as_view(),name='patch-property'),
    path('delete-property/<int:pk>/',delete_property.as_view(),name='delete-property'),
]