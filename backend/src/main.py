
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.config import settings
from src.api.routes.auth import router as auth_router
from src.api.routes.categories import router as categories_router
from src.api.routes.expenses import router as expenses_router
from src.api.routes.income import router as income_router
from src.api.routes.balance_adjustments import router as balance_adjustments_router
from src.api.routes.dashboard import router as dashboard_router
from src.api.routes.budgets import router as budgets_router


app = FastAPI(
    title="Spendly API",
    description="Personal Expense Management API",
    version="1.0.0",
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(categories_router)
app.include_router(expenses_router)
app.include_router(income_router)
app.include_router(balance_adjustments_router)
app.include_router(dashboard_router)
app.include_router(budgets_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to Spendly API"
    }
