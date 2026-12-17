# Django Inventory Forecast API

A starter inventory API with warehouses, signed stock movements, and a transparent moving-average demand forecast.

## Features
- Manage products and warehouse locations.
- Record stock movements (positive = inbound, negative = outbound).
- Calculate current stock from movement history.
- Generate a simple daily-demand forecast from recent outbound movements.
- Persist forecast snapshots for later inspection.

## Stack
- Python 3.12+
- Django 6.1.4
- Django REST Framework
- SQLite by default.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## API
- `GET/POST /api/v1/products/`
- `GET/POST /api/v1/warehouses/`
- `GET/POST /api/v1/movements/`
- `GET /api/v1/stock/?product={id}&warehouse={id}`
- `POST /api/v1/forecasts/` with `{"product":1,"warehouse":1,"history_days":30,"horizon_days":14}`

The forecast is a baseline moving average of daily outbound quantities, not a trained machine-learning model. It assumes recent demand is representative and does not account for seasonality, promotions, lead times, stockouts, or supply constraints.

## Production considerations
Add authentication, tenant isolation, pagination, database constraints for inventory invariants, idempotency for imported movements, and tests. Review the forecast assumptions before using outputs for purchasing decisions.
