from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = [
            'id',
            'order',
            'amount',
            'transaction_id',
            'status',
            'created_at'
        ]
        read_only_fields = [
            'id',
            'amount',
            'transaction_id',
            'status',
            'created_at'
        ]
class PaymentCreateSerializer(serializers.Serializer):
    order = serializers.IntegerField()