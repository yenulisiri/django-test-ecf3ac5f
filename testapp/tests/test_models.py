from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5'),
            input2=Decimal('3'),
            operation='+'
        )
        self.assertEqual(str(calculation), '5.0000000000 + 3.0000000000 = None') #Result will be calculated in serializer

    def test_model_validation_min_value(self):
        with self.assertRaises(ValidationError):
            Calculation.objects.create(
                input1=Decimal('-1'),
                input2=Decimal('3'),
                operation='+'
            )
        with self.assertRaises(ValidationError):
            Calculation.objects.create(
                input1=Decimal('5'),
                input2=Decimal('-3'),
                operation='+'
            )

    def test_model_methods(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5'),
            input2=Decimal('3'),
            operation='+',
            result=Decimal('8.0000000000')
        )
        self.assertEqual(str(calculation), '5.0000000000 + 3.0000000000 = 8.0000000000')

        calculation = Calculation.objects.create(
            input1=Decimal('5'),
            input2=Decimal('3'),
            operation='+',
            error="Some error"
        )
        self.assertEqual(str(calculation), '5.0000000000 + 3.0000000000 = Some error')