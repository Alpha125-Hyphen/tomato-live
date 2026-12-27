from rest_framework import serializers
from .models import OrderTracking


class OrderTrackingSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderTracking
        fields = [
            'id',
            'order',
            'latitude',
            'longitude',
            'updated_at'
        ]