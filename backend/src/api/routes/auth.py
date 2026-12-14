from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.api.dependencies.database import get_db
from src.api.schemas.auth import RegisterRequest, UserResponse, LoginRequest, TokenResponse
from src.adapters.persistence.user_repository import SQLAlchemyUserRepository
from src.application.use_cases.register_user import RegisterUser
from src.application.use_cases.login_user import LoginUser
from src.api.dependencies.auth import get_current_user
from src.adapters.persistence.income_repository import SQLAlchemyIncomeRepository

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_user(
    request: RegisterRequest,
    db: Session = Depends(get_db),
):
    user_repository = SQLAlchemyUserRepository(db)
    income_repository = SQLAlchemyIncomeRepository(db)

    register_use_case = RegisterUser(
        user_repository,
        income_repository,
    )

    try:
        user = register_use_case.execute(
            full_name=request.full_name,
            email=str(request.email),
            password=request.password,
            monthly_earning=request.monthly_earning,
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error),
        )

    return user

@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
)
def login_user(
    request: LoginRequest,
    db: Session = Depends(get_db),
):
    user_repository = SQLAlchemyUserRepository(db)
    login_use_case = LoginUser(user_repository)

    try:
        access_token = login_use_case.execute(
            email=str(request.email),
            password=request.password,
        )
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return TokenResponse(access_token=access_token)

@router.get("/me", response_model=UserResponse)
def get_my_profile(
    current_user=Depends(get_current_user),
):
    return current_user