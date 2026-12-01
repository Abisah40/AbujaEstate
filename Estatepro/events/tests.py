from django.urls import reverse
from rest_framework.test import APITestCase

from AccountAuth.models import User
from .models import create_events


class EventCreateTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email='event-creator@example.com',
            password='test-password',
            first_name='Amina',
            phone_number='08012345678',
        )
        self.client.force_authenticate(user=self.user)

    def test_created_by_is_authenticated_user(self):
        response = self.client.post(
            reverse('create-events'),
            {
                'title': 'Open house',
                'description': 'A property open house',
                'created_by': 'some other user',
            },
            format='json',
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['created_by'], 'Amina')
        event = create_events.objects.get(pk=response.data['id'])
        self.assertEqual(event.created_by, self.user)
