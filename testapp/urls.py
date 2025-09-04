from django.urls import path
from . import views

urlpatterns = [
    path('calculations/', views.CalculationListCreateAPIView.as_view(), name='calculation-list-create'),
    path('calculations/<int:pk>/', views.CalculationRetrieveUpdateDestroyAPIView.as_view(), name='calculation-retrieve-update-destroy'),
]