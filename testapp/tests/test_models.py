from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input_1=5,
            input_2=3,
            operation='add'
        )
        self.assertEqual(calculation.input_1, 5)
        self.assertEqual(calculation.input_2, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)
        self.assertIsNone(calculation.error)

    def test_model_validation_division_by_zero(self):
        calculation = Calculation(
            input_1=10,
            input_2=0,
            operation='divide'
        )
        calculation.save()
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, "Division by zero is not allowed.")

    def test_model_methods_addition(self):
        calculation = Calculation(
            input_1=5,
            input_2=3,
            operation='add'
        )
        calculation.save()
        self.assertEqual(calculation.result, 8)
        self.assertIsNone(calculation.error)

    def test_model_methods_subtraction(self):
        calculation = Calculation(
            input_1=5,
            input_2=3,
            operation='subtract'
        )
        calculation.save()
        self.assertEqual(calculation.result, 2)
        self.assertIsNone(calculation.error)

    def test_model_methods_multiplication(self):
        calculation = Calculation(
            input_1=5,
            input_2=3,
            operation='multiply'
        )
        calculation.save()
        self.assertEqual(calculation.result, 15)
        self.assertIsNone(calculation.error)

    def test_model_methods_division(self):
        calculation = Calculation(
            input_1=15,
            input_2=3,
            operation='divide'
        )
        calculation.save()
        self.assertEqual(calculation.result, 5)
        self.assertIsNone(calculation.error)

    def test_model_string_representation(self):
        calculation = Calculation(
            input_1=5,
            input_2=3,
            operation='add'
        )
        calculation.save()
        self.assertEqual(str(calculation), "5.0000000000 add 3.0000000000 = 8.0000000000")

    def test_model_string_representation_with_error(self):
        calculation = Calculation(
            input_1=10,
            input_2=0,
            operation='divide'
        )
        calculation.save()
        self.assertEqual(str(calculation), "10.0000000000 divide 0.0000000000 = Error")