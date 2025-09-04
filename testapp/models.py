from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal
from django.utils import timezone

class Calculation(models.Model):
    input1 = models.DecimalField(max_digits=20, decimal_places=10, validators=[MinValueValidator(Decimal('0'))])
    input2 = models.DecimalField(max_digits=20, decimal_places=10, validators=[MinValueValidator(Decimal('0'))])
    operation = models.CharField(max_length=1, choices=[('+', '+'), ('-', '-'), ('*', '*'), ('/', '/')])
    result = models.DecimalField(max_digits=20, decimal_places=10, null=True, blank=True)
    error = models.CharField(max_length=255, null=True, blank=True)
    timestamp = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.input1} {self.operation} {self.input2} = {self.result or self.error}'