from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class IncomeCreateRequest(BaseModel):
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    income_date: date
    source: str | None = Field(default=None, max_length=100)
    note: str | None = Field(default=None, max_length=500)


class IncomeUpdateRequest(BaseModel):
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    income_date: date
    source: str | None = Field(default=None, max_length=100)
    note: str | None = Field(default=None, max_length=500)


class IncomeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    amount: Decimal
    income_date: date
    source: str | None
    note: str | None
    created_at: datetime
    updated_at: datetime