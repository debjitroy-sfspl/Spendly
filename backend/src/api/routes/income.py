from uuid import UUID
from fastapi import APIRouter, Depends, status, HTTPException, Response
from sqlalchemy.orm import Session

from src.adapters.persistence.income_repository import (
    SQLAlchemyIncomeRepository,
)

from src.api.dependencies.auth import get_current_user
from src.api.dependencies.database import get_db
from src.api.schemas.income import (
    IncomeCreateRequest,
    IncomeResponse,
    IncomeUpdateRequest,
)

from src.application.use_cases.income.add_income import AddIncome
from src.application.use_cases.income.get_income import (
    GetUserIncome,
)
from src.application.use_cases.income.get_income_by_id import GetIncomeById
from src.application.use_cases.income.update_income import UpdateIncome
from src.application.use_cases.income.delete_income import DeleteIncome

router = APIRouter(
    prefix="/income",
    tags=["Income"],
)


# CREATE INCOME
@router.post(
    "/",
    response_model=IncomeResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_income(
    income_data: IncomeCreateRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    income_repository = SQLAlchemyIncomeRepository(db)
    use_case = AddIncome(income_repository)

    return use_case.execute(
        user_id=current_user.id,
        amount=income_data.amount,
        income_date=income_data.income_date,
        source=income_data.source,
        note=income_data.note,
    )

# GET ALL INCOME
@router.get(
    "/",
    response_model=list[IncomeResponse],
)
def get_all_income(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    income_repository = SQLAlchemyIncomeRepository(db)
    use_case = GetUserIncome(income_repository)

    return use_case.execute(user_id=current_user.id)

# GET INCOME BY ID
@router.get(
    "/{income_id}",
    response_model=IncomeResponse,
)
def get_income(
    income_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    income_repository = SQLAlchemyIncomeRepository(db)
    use_case = GetIncomeById(income_repository)

    income = use_case.execute(
        income_id=income_id,
        user_id=current_user.id,
    )

    if income is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Income not found",
        )

    return income

# UPDATE INCOME
@router.put(
    "/{income_id}",
    response_model=IncomeResponse,
)
def update_income(
    income_id: UUID,
    income_data: IncomeUpdateRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    income_repository = SQLAlchemyIncomeRepository(db)
    use_case = UpdateIncome(income_repository)

    income = use_case.execute(
        income_id=income_id,
        user_id=current_user.id,
        amount=income_data.amount,
        income_date=income_data.income_date,
        source=income_data.source,
        note=income_data.note,
    )

    if income is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Income not found",
        )

    return income

# DELETE INCOME
@router.delete(
    "/{income_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_income(
    income_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    income_repository = SQLAlchemyIncomeRepository(db)
    use_case = DeleteIncome(income_repository)

    deleted = use_case.execute(
        income_id=income_id,
        user_id=current_user.id,
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Income not found",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)