from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal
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
        Calculation.objects.create(input1=Decimal('5'), input2=Decimal('3'), operation='+')
        url = reverse('calculation-list-create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_post_endpoint_success(self):
        url = reverse('calculation-list-create')
        data = {
            'input1': '5',
            'input2': '3',
            'operation': '+'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, Decimal('8.0000000000'))
        self.assertIsNone(calculation.error)

        url = reverse('calculation-list-create')
        data = {
            'input1': '10',
            'input2': '6',
            'operation': '-'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 2)
        calculation = Calculation.objects.last()
        self.assertEqual(calculation.result, Decimal('4.0000000000'))
        self.assertIsNone(calculation.error)

        url = reverse('calculation-list-create')
        data = {
            'input1': '2.5',
            'input2': '4.2',
            'operation': '*'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 3)
        calculation = Calculation.objects.last()
        self.assertEqual(calculation.result, Decimal('10.5000000000'))
        self.assertIsNone(calculation.error)

        url = reverse('calculation-list-create')
        data = {
            'input1': '7.5',
            'input2': '2.5',
            'operation': '/'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 4)
        calculation = Calculation.objects.last()
        self.assertEqual(calculation.result, Decimal('3.0000000000'))
        self.assertIsNone(calculation.error)

    def test_post_endpoint_failure(self):
        url = reverse('calculation-list-create')
        data = {
            'input1': '10',
            'input2': '0',
            'operation': '/'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, "Division by zero")

        url = reverse('calculation-list-create')
        data = {
            'input1': '10',
            'operation': '/'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Calculation.objects.count(), 1) #Calculation should not be created

    def test_retrieve_update_destroy_api_view(self):
        calculation = Calculation.objects.create(input1=Decimal('5'), input2=Decimal('3'), operation='+', result=Decimal('8.0000000000'))
        url = reverse('calculation-retrieve-update-destroy', kwargs={'pk': calculation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Decimal(response.data['result']), Decimal('8.0000000000'))

        data = {'input1': '10', 'input2': '5', 'operation': '-'}
        response = self.client.put(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        calculation.refresh_from_db()
        self.assertEqual(calculation.result, Decimal('5.0000000000'))

        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)