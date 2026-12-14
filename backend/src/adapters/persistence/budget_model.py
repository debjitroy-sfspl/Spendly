
from sqlalchemy import (
    Column,
    String,
    Numeric,
    Integer,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint,
    func,
)
from sqlalchemy import ForeignKeyConstraint
from src.adapters.persistence.database import Base


class BudgetModel(Base):
    __tablename__ = "budgets"

    id = Column(String(36), primary_key=True, index=True)

    user_id = Column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    category_id = Column(String(36), nullable=False)

    monthly_limit = Column(Numeric(12, 2), nullable=False)

    month = Column(Integer, nullable=False)
    year = Column(Integer, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "category_id",
            "month",
            "year",
            name="uq_user_category_month_year",
        ),
        ForeignKeyConstraint(
            ["category_id", "user_id"],
            ["categories.id", "categories.user_id"],
            ondelete="CASCADE",
        ),
        CheckConstraint("monthly_limit > 0", name="check_budget_limit_positive"),
        CheckConstraint("month >= 1 AND month <= 12", name="check_budget_month"),
    )
