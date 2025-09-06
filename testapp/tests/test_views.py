from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)

    def test_get_endpoint(self):
        calculation = Calculation.objects.create(
            input_1=5,
            input_2=3,
            operation='add'
        )
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['input_1'], '5.0000000000')
        self.assertEqual(response.data['input_2'], '3.0000000000')
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], '8.0000000000')
        self.assertIsNone(response.data['error'])

    def test_get_endpoint_list(self):
        Calculation.objects.create(input_1=5, input_2=3, operation='add')
        Calculation.objects.create(input_1=10, input_2=2, operation='subtract')
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_get_endpoint_not_found(self):
        url = reverse('calculation-detail', kwargs={'pk': 999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)


    def test_post_endpoint(self):
        url = reverse('calculation-list')
        data = {
            'input_1': 5,
            'input_2': 3,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.input_1, 5)
        self.assertEqual(calculation.input_2, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)
        self.assertIsNone(calculation.error)

    def test_post_endpoint_invalid_data(self):
        url = reverse('calculation-list')
        data = {
            'input_1': 5,
            'input_2': 3,
            'operation': 'invalid'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('operation', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_put_endpoint(self):
        calculation = Calculation.objects.create(input_1=5, input_2=3, operation='add')
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {'input_1': 10, 'input_2': 2, 'operation': 'subtract'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        calculation.refresh_from_db()
        self.assertEqual(calculation.input_1, 10)
        self.assertEqual(calculation.input_2, 2)
        self.assertEqual(calculation.operation, 'subtract')
        self.assertEqual(calculation.result, 8)
        self.assertIsNone(calculation.error)

    def test_put_endpoint_not_found(self):
        url = reverse('calculation-detail', kwargs={'pk': 999})
        data = {'input_1': 10, 'input_2': 2, 'operation': 'subtract'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_put_endpoint_invalid_data(self):
        calculation = Calculation.objects.create(input_1=5, input_2=3, operation='add')
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {'input_1': 10, 'input_2': 2, 'operation': 'invalid'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('operation', response.data)

    def test_delete_endpoint(self):
         calculation = Calculation.objects.create(input_1=5, input_2=3, operation='add')
         url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
         response = self.client.delete(url)
         self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
         self.assertEqual(Calculation.objects.count(), 0)

    def test_delete_endpoint_not_found(self):
         url = reverse('calculation-detail', kwargs={'pk': 999})
         response = self.client.delete(url)
         self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)