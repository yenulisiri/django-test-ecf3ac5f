from rest_framework import generics
from .models import Calculation
from .serializers import CalculationSerializer
from rest_framework.exceptions import APIException

class CalculationListCreateAPIView(generics.ListCreateAPIView):
    queryset = Calculation.objects.all().order_by('-timestamp')
    serializer_class = CalculationSerializer

    def perform_create(self, serializer):
        try:
             serializer.save()
        except Exception as e:
             raise APIException(str(e))

class CalculationRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Calculation.objects.all()
    serializer_class = CalculationSerializer