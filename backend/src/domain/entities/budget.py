
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from uuid import UUID


@dataclass
class Budget:
    id: UUID
    user_id: UUID
    category_id: UUID
    monthly_limit: Decimal
    month: int
    year: int
    created_at: datetime | None = None
    updated_at: datetime | None = None
