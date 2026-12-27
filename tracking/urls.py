from django.urls import path
from .views import OrderTrackingView

urlpatterns = [
    path('<int:pk>/', OrderTrackingView.as_view(), name='order-tracking'),
]