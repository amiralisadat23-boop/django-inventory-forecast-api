from rest_framework import serializers
from .models import Product, Warehouse, StockMovement, ForecastSnapshot

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"
        read_only_fields = ["id", "created_at"]

class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = "__all__"

class StockMovementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockMovement
        fields = "__all__"
        read_only_fields = ["id", "created_at"]

    def validate(self, attrs):
        delta = attrs.get("quantity_delta", getattr(self.instance, "quantity_delta", 0))
        kind = attrs.get("movement_type", getattr(self.instance, "movement_type", None))
        if kind == StockMovement.INBOUND and delta <= 0:
            raise serializers.ValidationError({"quantity_delta": "Inbound quantity must be positive."})
        if kind == StockMovement.OUTBOUND and delta >= 0:
            raise serializers.ValidationError({"quantity_delta": "Outbound quantity must be negative."})
        if delta == 0:
            raise serializers.ValidationError({"quantity_delta": "Quantity delta cannot be zero."})
        return attrs

class ForecastRequestSerializer(serializers.Serializer):
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())
    warehouse = serializers.PrimaryKeyRelatedField(queryset=Warehouse.objects.all())
    history_days = serializers.IntegerField(min_value=7, max_value=365, default=30)
    horizon_days = serializers.IntegerField(min_value=1, max_value=180, default=14)

class ForecastSnapshotSerializer(serializers.ModelSerializer):
    class Meta:
        model = ForecastSnapshot
        fields = "__all__"
        read_only_fields = ["id", "generated_at", "method"]
