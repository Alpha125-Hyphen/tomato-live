from rest_framework import serializers
from .models import Rider


class RiderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rider
        fields = [
            'id',
            'user',
            'is_available',
            'latitude',
            'longitude'
        ]
        read_only_fields = ['id', 'user']

class RiderLocationSerializer(serializers.Serializer):
    latitude = serializers.DecimalField(max_digits=9, decimal_places=6)
    longitude = serializers.DecimalField(max_digits=9, decimal_places=6)