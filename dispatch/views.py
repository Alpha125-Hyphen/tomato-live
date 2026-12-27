
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.db import transaction

from .models import Dispatch
from .serializers import DispatchSerializer


class DispatchListView(generics.ListAPIView):
    serializer_class = DispatchSerializer
    permission_classes = [permissions.IsAdminUser]

    def get_queryset(self):
        return Dispatch.objects.all()


class RiderDispatchView(generics.ListAPIView):
    serializer_class = DispatchSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Dispatch.objects.filter(
            rider=self.request.user,
            status='offered'
        )


class AcceptDispatchView(APIView):
    serializer_class = DispatchSerializer
    permission_classes = [permissions.IsAuthenticated]

    @transaction.atomic
    def post(self, request, dispatch_id):
        dispatch = get_object_or_404(
            Dispatch.objects.select_for_update(),
            id=dispatch_id,
            rider=request.user,
            status='offered'
        )

        dispatch.status = 'accepted'
        dispatch.save()

        dispatch.order.status = 'picked_up'
        dispatch.order.save(
            update_fields=['status', 'updated_at']
        )

        return Response({
            'message': 'Order accepted successfully',
            'dispatch_id': dispatch.id,
            'order_id': dispatch.order.id
        }, status=status.HTTP_200_OK)
