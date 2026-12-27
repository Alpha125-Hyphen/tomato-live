from rest_framework import serializers
from .models import Order, OrderItem
from restaurant_app.models import MenuItem


class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['menu_item', 'quantity']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'customer',
            'items',
            'total_amount',
            'status',
            'created_at'
        ]
        read_only_fields = [
            'id',
            'customer',
            'total_amount',
            'status',
            'created_at'
        ]

    def create(self, validated_data):
        items_data = validated_data.pop('items')

        total = 0
        for item_data in items_data:
            menu_item = item_data['menu_item']
            quantity = item_data['quantity']

            if not menu_item.is_available:
                raise serializers.ValidationError(
                    f"{menu_item.name} is not available."
                )

            total += menu_item.price * quantity

        order = Order.objects.create(
            total_amount=total,
            **validated_data
        )

        for item_data in items_data:
            menu_item = item_data['menu_item']
            quantity = item_data['quantity']

            OrderItem.objects.create(
                order=order,
                menu_item=menu_item,
                quantity=quantity,
                price=menu_item.price
            )

        return order