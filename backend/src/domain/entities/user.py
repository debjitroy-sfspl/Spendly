
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from uuid import UUID


@dataclass
class User:
    id: UUID
    full_name: str
    email: str
    hashed_password: str
    monthly_earning: Decimal = Decimal("0.00")
    is_active: bool = True
    created_at: datetime | None = None
