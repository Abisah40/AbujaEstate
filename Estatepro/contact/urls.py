from django.urls import path
from .views import ContactUs,DeleteContact,UpdateContact,ListContactView

urlpatterns = [
    path('contact-us/', ContactUs.as_view(), name= 'contact-us'),
    path('list-contact/', ListContactView.as_view(), name= 'list-contact'),
    path('update-contact/<int:pk>/', UpdateContact.as_view(), name= 'update-contact'),
    path('delete-contact/<int:pk>/', DeleteContact.as_view(), name= 'delete-contact'),
]