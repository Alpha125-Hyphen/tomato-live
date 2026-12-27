
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Rider
from .serializers import RiderSerializer, RiderLocationSerializer
from dispatch.models import Dispatch
from tracking.models import OrderTracking


class RiderProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = RiderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return Rider.objects.get(user=self.request.user)


class RiderLocationUpdateView(APIView):
    serializer_class = RiderLocationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            rider = Rider.objects.get(user=request.user)
        except Rider.DoesNotExist:
            return Response(
                {'error': 'Rider profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        latitude = request.data.get('latitude')
        longitude = request.data.get('longitude')

        if latitude is None or longitude is None:
            return Response(
                {'error': 'Latitude and longitude are required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            latitude = float(latitude)
            longitude = float(longitude)

            if not (-90 <= latitude <= 90):
                raise ValueError()

            if not (-180 <= longitude <= 180):
                raise ValueError()

        except (ValueError, TypeError):
            return Response(
                {'error': 'Invalid latitude or longitude'},
                status=status.HTTP_400_BAD_REQUEST
            )

        rider.latitude = latitude
        rider.longitude = longitude
        rider.save(update_fields=['latitude', 'longitude'])

        dispatches = Dispatch.objects.filter(
            rider=request.user,
            status='accepted'
        ).select_related('order')

        for dispatch in dispatches:
            OrderTracking.objects.update_or_create(
                order=dispatch.order,
                defaults={
                    'latitude': rider.latitude,
                    'longitude': rider.longitude
                }
            )

        return Response({
            'message': 'Location updated successfully',
            'latitude': rider.latitude,
            'longitude': rider.longitude
        }, status=status.HTTP_200_OK)
