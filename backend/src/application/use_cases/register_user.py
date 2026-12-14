from datetime import date
from decimal import Decimal
from uuid import uuid4

from src.domain.entities.user import User
from src.domain.entities.income import Income
from src.ports.repositories.user_repository import UserRepository
from src.ports.repositories.income_repository import IncomeRepository
from src.adapters.security.password import hash_password


class RegisterUser:

    def __init__(
        self,
        user_repository: UserRepository,
        income_repository: IncomeRepository,
    ):
        self.user_repository = user_repository
        self.income_repository = income_repository

    def execute(
        self,
        full_name: str,
        email: str,
        password: str,
        monthly_earning: Decimal = Decimal("0.00"),
    ) -> User:

        existing_user = self.user_repository.get_by_email(email)

        if existing_user:
            raise ValueError("Email already registered")

        hashed_password = hash_password(password)

        user = User(
            id=uuid4(),
            full_name=full_name,
            email=email,
            hashed_password=hashed_password,
            monthly_earning=monthly_earning,
        )

        created_user = self.user_repository.create(user)

        # Record initial income during registration
        if monthly_earning > 0:
            initial_income = Income(
                id=uuid4(),
                user_id=created_user.id,
                amount=monthly_earning,
                income_date=date.today(),
                source="Initial Balance",
                note="Initial income recorded during registration",
            )

            self.income_repository.create(initial_income)

        return created_user