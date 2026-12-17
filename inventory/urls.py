from django.urls import path
from .views import (
    ProductListCreateView, WarehouseListCreateView,
    StockMovementListCreateView, StockLevelView, ForecastCreateView,
)

urlpatterns = [
    path("products/", ProductListCreateView.as_view(), name="product-list"),
    path("warehouses/", WarehouseListCreateView.as_view(), name="warehouse-list"),
    path("movements/", StockMovementListCreateView.as_view(), name="movement-list"),
    path("stock/", StockLevelView.as_view(), name="stock-level"),
    path("forecasts/", ForecastCreateView.as_view(), name="forecast-create"),
]
