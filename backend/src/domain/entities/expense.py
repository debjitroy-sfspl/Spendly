from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID


@dataclass
class Expense:
    id: UUID
    user_id: UUID
    category_id: UUID
    amount: Decimal
    expense_date: date
    note: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None