# Bucci Dash API

## Run locally

```powershell
uv sync
uv run fastapi dev src/main.py
```

## Migrations

```powershell
uv run alembic upgrade head
uv run alembic revision --autogenerate -m "describe change"
```
