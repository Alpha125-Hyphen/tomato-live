from django.urls import path
from .views import (
    DispatchListView,
    RiderDispatchView,
    AcceptDispatchView
)

urlpatterns = [
    path('', DispatchListView.as_view()),
    path('my-offers/', RiderDispatchView.as_view()),
    path(
        '<int:dispatch_id>/accept/',
        AcceptDispatchView.as_view()
    ),
]