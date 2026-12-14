from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ExpenseCreate(BaseModel):
    category_id: UUID
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    expense_date: date
    note: str | None = Field(default=None, max_length=500)


class ExpenseUpdate(BaseModel):
    category_id: UUID
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    expense_date: date
    note: str | None = Field(default=None, max_length=500)


class ExpenseResponse(BaseModel):
    id: UUID
    category_id: UUID
    amount: Decimal
    expense_date: date
    note: str | None
    created_at: datetime | None
    updated_at: datetime | None

    model_config = ConfigDict(from_attributes=True)