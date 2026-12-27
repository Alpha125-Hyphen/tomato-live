from django.urls import path
from .views import CreatePaymentView, MyPaymentsView

urlpatterns = [
    path('create/', CreatePaymentView.as_view()),
    path('my-payments/', MyPaymentsView.as_view()),
]