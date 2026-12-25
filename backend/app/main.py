"""FastAPI application entry point.

Run locally:  alembic upgrade head            (from the backend/ folder; makes the tables)
              uvicorn app.main:app --reload
API docs:     http://localhost:8000/docs
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.guards import install_guards
from app.routers import activity, auth, balances, bill_scan, expenses, export, groups, settlements

settings = get_settings()
app = FastAPI(title=settings.app_name, version="0.1.0")

install_guards(app)
# Added after the guards, so it wraps around them. Then a refusal has the CORS headers too, and the
# web app can read the reason.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(groups.router)
app.include_router(expenses.router)
app.include_router(settlements.router)
app.include_router(balances.router)
app.include_router(bill_scan.router)
app.include_router(activity.router)
app.include_router(export.router)


@app.get("/health", tags=["meta"])
def health() -> dict[str, str]:
    return {"status": "ok", "environment": settings.environment}
