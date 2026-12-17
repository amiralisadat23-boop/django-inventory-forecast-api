from django.contrib import admin
from .models import Product, Warehouse, StockMovement, ForecastSnapshot

admin.site.register(Product)
admin.site.register(Warehouse)

@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ("product", "warehouse", "movement_type", "quantity_delta", "occurred_at")
    list_filter = ("movement_type", "warehouse")
    search_fields = ("product__sku", "reference")

@admin.register(ForecastSnapshot)
class ForecastSnapshotAdmin(admin.ModelAdmin):
    list_display = ("product", "warehouse", "average_daily_demand", "projected_demand", "generated_at")
    readonly_fields = [field.name for field in ForecastSnapshot._meta.fields]
