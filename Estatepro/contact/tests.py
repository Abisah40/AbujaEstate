from django.core import mail
from django.test import override_settings
from django.urls import reverse
from rest_framework.test import APITestCase


@override_settings(
    EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend',
    DEFAULT_FROM_EMAIL='Estatepro <no-reply@example.com>',
)
class ContactUsTests(APITestCase):
    def test_same_email_can_submit_multiple_contact_requests(self):
        payload = {
            'fullname': 'Amina Example',
            'email': 'amina@example.com',
            'phone_number': '08012345678',
            'description': 'Please contact me about a property.',
        }

        first_response = self.client.post(
            reverse('contact-us'),
            payload,
            format='json',
        )
        second_response = self.client.post(
            reverse('contact-us'),
            payload,
            format='json',
        )

        self.assertEqual(first_response.status_code, 201)
        self.assertEqual(second_response.status_code, 201)
        self.assertEqual(len(mail.outbox), 2)
        self.assertEqual(mail.outbox[0].to, [payload['email']])
        self.assertEqual(mail.outbox[1].to, [payload['email']])
