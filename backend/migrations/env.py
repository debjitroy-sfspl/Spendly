
from logging.config import fileConfig

from alembic import context

from src.config import settings
from src.adapters.persistence.database import Base, engine
from src.adapters.persistence.user_model import UserModel
from src.adapters.persistence.category_model import CategoryModel
from src.adapters.persistence.expense_model import ExpenseModel
from src.adapters.persistence.income_model import IncomeModel
from src.adapters.persistence.balance_adjustment_model import BalanceAdjustmentModel
from src.adapters.persistence.budget_model import BudgetModel
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# SQLAlchemy metadata for Alembic autogenerate
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Run migrations without creating a database connection."""

    context.configure(
        url=settings.DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations using the existing SQLAlchemy engine."""

    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
