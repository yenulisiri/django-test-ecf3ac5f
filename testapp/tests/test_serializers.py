from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer
from decimal import Decimal


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {
            'input1': Decimal('5'),
            'input2': Decimal('3'),
            'operation': '+'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, Decimal('8.0000000000'))
        self.assertIsNone(calculation.error)

        data = {
            'input1': Decimal('10'),
            'input2': Decimal('6'),
            'operation': '-'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, Decimal('4.0000000000'))
        self.assertIsNone(calculation.error)

        data = {
            'input1': Decimal('2.5'),
            'input2': Decimal('4.2'),
            'operation': '*'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, Decimal('10.5000000000'))
        self.assertIsNone(calculation.error)

        data = {
            'input1': Decimal('7.5'),
            'input2': Decimal('2.5'),
            'operation': '/'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, Decimal('3.0000000000'))
        self.assertIsNone(calculation.error)

    def test_serializer_invalid_data(self):
        data = {
            'input1': Decimal('10'),
            'input2': Decimal('0'),
            'operation': '/'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())  # Validation in create method

        calculation = serializer.save()
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, "Division by zero")

        data = {
            'input1': Decimal('10'),
            'operation': '/'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertEqual(serializer.errors['non_field_errors'][0], "Must provide input1, input2, and operation.")

        data = {
            'input1': 'not a decimal',
            'input2': Decimal('5'),
            'operation': '+'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertEqual(serializer.errors['non_field_errors'][0], "input1 and input2 must be valid decimal numbers.")

        data = {
            'input1': Decimal('5'),
            'input2': Decimal('5'),
            'operation': '^'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertEqual(serializer.errors['non_field_errors'][0], "Invalid operation.")