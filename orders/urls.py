
from django.urls import path
from .views import OrderCreateView
from .views import OrderCreateView, MyOrdersView

urlpatterns = [
    path('', OrderCreateView.as_view(), name='create-order'),
    path('my-orders/', MyOrdersView.as_view(), name='my-orders'),
]
