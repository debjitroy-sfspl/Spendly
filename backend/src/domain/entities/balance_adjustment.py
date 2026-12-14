from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID


@dataclass
class BalanceAdjustment:
    id: UUID
    user_id: UUID
    amount: Decimal
    adjustment_date: date
    note: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None