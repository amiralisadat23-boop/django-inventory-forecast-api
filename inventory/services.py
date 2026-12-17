from datetime import timedelta
from decimal import Decimal
from django.db.models import Sum
from django.utils import timezone
from .models import StockMovement, ForecastSnapshot

def get_current_stock(product, warehouse):
    total = StockMovement.objects.filter(product=product, warehouse=warehouse).aggregate(
        total=Sum("quantity_delta")
    )["total"]
    return total or 0

def generate_moving_average_forecast(product, warehouse, history_days=30, horizon_days=14):
    end = timezone.now()
    start = end - timedelta(days=history_days)
    outbound = StockMovement.objects.filter(
        product=product,
        warehouse=warehouse,
        occurred_at__gte=start,
        occurred_at__lte=end,
        quantity_delta__lt=0,
    ).aggregate(total=Sum("quantity_delta"))["total"] or 0

    daily_demand = (Decimal(abs(outbound)) / Decimal(history_days)).quantize(Decimal("0.001"))
    projected = (daily_demand * Decimal(horizon_days)).quantize(Decimal("0.001"))
    snapshot = ForecastSnapshot.objects.create(
        product=product,
        warehouse=warehouse,
        history_days=history_days,
        horizon_days=horizon_days,
        average_daily_demand=daily_demand,
        projected_demand=projected,
    )
    return snapshot
