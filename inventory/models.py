from django.db import models
from django.db.models import Sum

class Product(models.Model):
    sku = models.CharField(max_length=80, unique=True)
    name = models.CharField(max_length=180)
    unit = models.CharField(max_length=24, default="unit")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sku} - {self.name}"

class Warehouse(models.Model):
    code = models.SlugField(max_length=80, unique=True)
    name = models.CharField(max_length=160)
    location = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.code

class StockMovement(models.Model):
    INBOUND = "inbound"
    OUTBOUND = "outbound"
    ADJUSTMENT = "adjustment"
    MOVEMENT_TYPES = [(INBOUND, "Inbound"), (OUTBOUND, "Outbound"), (ADJUSTMENT, "Adjustment")]

    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name="movements")
    warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, related_name="movements")
    movement_type = models.CharField(max_length=16, choices=MOVEMENT_TYPES)
    quantity_delta = models.IntegerField(help_text="Positive adds stock; negative removes stock.")
    reference = models.CharField(max_length=120, blank=True)
    occurred_at = models.DateTimeField(db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-occurred_at"]
        indexes = [models.Index(fields=["product", "warehouse", "occurred_at"])]

    def __str__(self):
        return f"{self.product.sku} {self.quantity_delta}"

class ForecastSnapshot(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE)
    history_days = models.PositiveSmallIntegerField()
    horizon_days = models.PositiveSmallIntegerField()
    average_daily_demand = models.DecimalField(max_digits=12, decimal_places=3)
    projected_demand = models.DecimalField(max_digits=12, decimal_places=3)
    generated_at = models.DateTimeField(auto_now_add=True)
    method = models.CharField(max_length=40, default="moving_average")

    class Meta:
        ordering = ["-generated_at"]
