from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID


@dataclass
class Income:
    id: UUID
    user_id: UUID
    amount: Decimal
    income_date: date
    source: str | None = None
    note: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None