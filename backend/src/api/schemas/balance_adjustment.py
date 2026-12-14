from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class BalanceAdjustmentCreateRequest(BaseModel):
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    adjustment_date: date
    note: str | None = Field(default=None, max_length=500)


class BalanceAdjustmentUpdateRequest(BaseModel):
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    adjustment_date: date
    note: str | None = Field(default=None, max_length=500)


class BalanceAdjustmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    amount: Decimal
    adjustment_date: date
    note: str | None
    created_at: datetime
    updated_at: datetime