
from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class User:
    id: UUID
    full_name: str
    email: str
    hashed_password: str
    is_active: bool = True
    created_at: datetime | None = None
