from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {
            'input_1': 5,
            'input_2': 3,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.input_1, 5)
        self.assertEqual(calculation.input_2, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)
        self.assertIsNone(calculation.error)

    def test_serializer_invalid_data(self):
        data = {
            'input_1': 5,
            'input_2': 3,
            'operation': 'invalid'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)

    def test_serializer_read_only_fields(self):
        data = {
            'input_1': 5,
            'input_2': 3,
            'operation': 'add',
            'result': 10,  # Attempt to set read-only field
            'error': 'Some error' # Attempt to set read-only field
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertNotEqual(calculation.result, 10) # Verify result is calculated, not set by input
        self.assertIsNone(calculation.error) # Verify error is calculated, not set by input
        self.assertEqual(calculation.result, 8)