from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions
from .models import Restaurant
from .serializers import RestaurantSerializer


class RestaurantCreateView(generics.CreateAPIView):

    serializer_class = RestaurantSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)