from django.test import TestCase
from django.urls import reverse

from .models import Item


class LostItemTests(TestCase):
    def test_create_item_redirects_to_details(self):
        response = self.client.post(
            reverse('lost-item'),
            {
                'name': 'Backpack',
                'category': 'Bag',
                'location': 'Library',
                'description': 'Blue backpack',
                'date': '2026-12-30',
            },
        )

        item = Item.objects.get()
        self.assertRedirects(
            response,
            reverse('find-item', kwargs={'item_id': item.pk}),
            fetch_redirect_response=False,
        )

    def test_blank_fields_are_rejected(self):
        response = self.client.post(
            reverse('lost-item'),
            {
                'name': ' ',
                'category': 'Bag',
                'location': 'Library',
                'description': 'Blue backpack',
                'date': '2026-12-30',
            },
        )

        self.assertEqual(response.status_code, 400)
        self.assertContains(
            response,
            'Please provide all fields with a valid date.',
            status_code=400,
        )

    def test_missing_item_returns_not_found(self):
        response = self.client.get(
            reverse('find-item', kwargs={'item_id': 999999})
        )

        self.assertEqual(response.status_code, 404)
