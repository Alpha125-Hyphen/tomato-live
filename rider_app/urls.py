from django.urls import path
from .views import RiderProfileView, RiderLocationUpdateView

urlpatterns = [
    path('profile/', RiderProfileView.as_view()),
    path('location/', RiderLocationUpdateView.as_view()),
]