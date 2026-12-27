from django.shortcuts import render
from rest_framework import generics, permissions
from restaurant_app.models import Restaurant
from restaurant_app.serializers import RestaurantSerializer


class OwnerRestaurantListCreateView(generics.ListCreateAPIView):
    serializer_class = RestaurantSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Restaurant.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)