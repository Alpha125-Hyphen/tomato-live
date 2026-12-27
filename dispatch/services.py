from django.db import transaction
from dispatch.models import Dispatch
from rider_app.models import Rider
from orders.models import Order


@transaction.atomic
def assign_rider(order):
    order = Order.objects.select_for_update().get(id=order.id)

    existing = Dispatch.objects.filter(order=order).first()

    if existing:
        return existing

    rider = (
        Rider.objects
        .select_for_update()
        .filter(is_available=True)
        .order_by('id')
        .first()
    )

    if not rider:
        return None

    rider.is_available = False
    rider.save(update_fields=['is_available'])

    dispatch = Dispatch.objects.create(
        order=order,
        rider=rider.user,
        status='offered'
    )

    return dispatch