from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation
from decimal import Decimal, InvalidOperation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'input1', 'input2', 'operation', 'result', 'error', 'timestamp']
        read_only_fields = ['id', 'result', 'error', 'timestamp']

    def validate(self, data):
        input1 = data.get('input1')
        input2 = data.get('input2')
        operation = data.get('operation')

        if not all([input1, input2, operation]):
            raise serializers.ValidationError("Must provide input1, input2, and operation.")

        if not isinstance(input1, Decimal) or not isinstance(input2, Decimal):
            raise serializers.ValidationError("input1 and input2 must be valid decimal numbers.")

        if operation not in ['+', '-', '*', '/']:
            raise serializers.ValidationError("Invalid operation.")

        return data

    def create(self, validated_data):
        input1 = validated_data['input1']
        input2 = validated_data['input2']
        operation = validated_data['operation']

        try:
            if operation == '+':
                result = input1 + input2
            elif operation == '-':
                result = input1 - input2
            elif operation == '*':
                result = input1 * input2
            elif operation == '/':
                if input2 == 0:
                    raise serializers.ValidationError("Division by zero is not allowed.")
                result = input1 / input2
            else:
                raise serializers.ValidationError("Invalid operation.")

            validated_data['result'] = result.quantize(Decimal("1E-10")) #Limit precision to 10 decimal places
            validated_data['error'] = None

        except ZeroDivisionError:
            validated_data['result'] = None
            validated_data['error'] = "Division by zero"

        except InvalidOperation as e:
            validated_data['result'] = None
            validated_data['error'] = str(e)

        return Calculation.objects.create(**validated_data)