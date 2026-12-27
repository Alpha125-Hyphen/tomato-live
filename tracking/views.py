from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions
from .models import OrderTracking
from .serializers import OrderTrackingSerializer


class OrderTrackingView(generics.RetrieveAPIView):
    serializer_class = OrderTrackingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return OrderTracking.objects.filter(
            order__customer=self.request.user
        )