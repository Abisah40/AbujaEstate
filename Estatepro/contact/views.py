from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .serializers import CustomFormSerializer
from .models import CustomForm
from AccountAuth.models import User
from rest_framework import generics,filters
from rest_framework.permissions import AllowAny,IsAdminUser,IsAuthenticated
# Create your views here.

# To contact us
class ContactUs(generics.CreateAPIView):
    queryset = CustomForm.objects.all()
    serializer_class = CustomFormSerializer
    permission_classes = [AllowAny]  # this is open to the public

    # To send email to user
    def perform_create(self, serializer):
        custom_form = serializer.save()
        send_mail(
            subject=f"contact {custom_form.id} created", #subject of the email
            #Content of the email
            message=f"Dear {custom_form.fullname}, your request has been successfully submitted. We will get back to you soon.",
            from_email= settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.DEFAULT_FROM_EMAIL], #checking the email of the user who submitted the form
            fail_silently=False,
        )
#[custom_form.email],
# To delete contact and Only admin user can access this privilege
class DeleteContact(generics.DestroyAPIView):
    queryset = CustomForm.objects.all()
    serializer_class = CustomFormSerializer
    permission_classes = [IsAuthenticated]

# To update contact and Only admin user can access this privilege
class UpdateContact(generics.UpdateAPIView):
    queryset = CustomForm.objects.all()
    serializer_class = CustomFormSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ['put']

# To view list of contact and Only admin user can access this privilege
class ListContactView(generics.ListAPIView):
    queryset = CustomForm.objects.all()
    serializer_class = CustomFormSerializer
    permission_classes = [AllowAny]

    # this enable search filter backend for the entire project
    filter_backends = [filters.SearchFilter]
    search_fields = ['email','phone_number']
