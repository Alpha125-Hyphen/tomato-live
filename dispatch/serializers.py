from rest_framework import serializers
from .models import Dispatch


class DispatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dispatch
        fields = [
            'id',
            'order',
            'rider',
            'status',
            'assigned_at',
            'updated_at'
        ]
        read_only_fields = [
            'id',
            'assigned_at',
            'updated_at'
        ]