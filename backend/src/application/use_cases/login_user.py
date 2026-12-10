from src.ports.repositories.user_repository import UserRepository
from src.adapters.security.password import verify_password
from src.adapters.security.jwt import create_access_token


class LoginUser:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, email: str, password: str) -> str:
        user = self.user_repository.get_by_email(email)

        if user is None or not user.is_active:
            raise ValueError("Invalid email or password")

        if not verify_password(password, user.hashed_password):
            raise ValueError("Invalid email or password")

        return create_access_token(subject=str(user.id))