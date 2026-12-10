from uuid import uuid4

from src.domain.entities.user import User
from src.ports.repositories.user_repository import UserRepository
from src.adapters.security.password import hash_password


class RegisterUser:

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(
        self,
        full_name: str,
        email: str,
        password: str,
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
        )

        return self.user_repository.create(user)