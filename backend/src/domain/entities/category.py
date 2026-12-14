
from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class Category:
    id: UUID
    user_id: UUID
    name: str
    description: str | None = None
    created_at: datetime | None = None
