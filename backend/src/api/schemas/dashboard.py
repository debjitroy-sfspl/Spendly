from decimal import Decimal

from pydantic import BaseModel


class DashboardSummaryResponse(BaseModel):
    available_balance: Decimal
    monthly_income: Decimal
    monthly_expenses: Decimal
    total_savings: Decimal