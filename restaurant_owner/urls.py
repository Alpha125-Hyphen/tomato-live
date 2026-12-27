from django.urls import path
from .views import OwnerRestaurantListCreateView

urlpatterns = [
    path('restaurants/', OwnerRestaurantListCreateView.as_view()),
]