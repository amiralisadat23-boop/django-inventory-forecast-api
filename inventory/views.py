from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Product, Warehouse, StockMovement
from .serializers import (
    ProductSerializer, WarehouseSerializer, StockMovementSerializer,
    ForecastRequestSerializer, ForecastSnapshotSerializer,
)
from .services import get_current_stock, generate_moving_average_forecast

class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all().order_by("sku")
    serializer_class = ProductSerializer

class WarehouseListCreateView(generics.ListCreateAPIView):
    queryset = Warehouse.objects.all().order_by("code")
    serializer_class = WarehouseSerializer

class StockMovementListCreateView(generics.ListCreateAPIView):
    queryset = StockMovement.objects.select_related("product", "warehouse").all()
    serializer_class = StockMovementSerializer

class StockLevelView(APIView):
    def get(self, request):
        product_id = request.query_params.get("product")
        warehouse_id = request.query_params.get("warehouse")
        if not product_id or not warehouse_id:
            return Response({"detail": "Both product and warehouse query parameters are required."}, status=400)
        try:
            product = Product.objects.get(pk=product_id)
            warehouse = Warehouse.objects.get(pk=warehouse_id)
        except (Product.DoesNotExist, Warehouse.DoesNotExist):
            return Response({"detail": "Product or warehouse not found."}, status=404)
        return Response({
            "product": product.pk, "sku": product.sku,
            "warehouse": warehouse.pk, "warehouse_code": warehouse.code,
            "on_hand": get_current_stock(product, warehouse),
        })

class ForecastCreateView(APIView):
    def post(self, request):
        serializer = ForecastRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        snapshot = generate_moving_average_forecast(**serializer.validated_data)
        return Response(ForecastSnapshotSerializer(snapshot).data, status=201)
