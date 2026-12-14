
from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from src.api.dependencies.database import get_db
from src.api.dependencies.auth import get_current_user
from src.api.schemas.budget import (
    BudgetCreate,
    BudgetUpdate,
    BudgetResponse,
)
from src.adapters.persistence.budget_repository import SQLAlchemyBudgetRepository
from src.adapters.persistence.category_model import CategoryModel
from src.domain.entities.budget import Budget
from src.application.use_cases.budget.create_budget import CreateBudget
from src.application.use_cases.budget.get_budgets import GetBudgets
from src.application.use_cases.budget.update_budget import UpdateBudget
from src.application.use_cases.budget.delete_budget import DeleteBudget

router = APIRouter(prefix="/budgets", tags=["Budgets"])


@router.post("/", response_model=BudgetResponse, status_code=status.HTTP_201_CREATED)
def create_budget(
    data: BudgetCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    category = db.query(CategoryModel).filter(
        CategoryModel.id == str(data.category_id),
        CategoryModel.user_id == str(current_user.id),
    ).first()

    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    repository = SQLAlchemyBudgetRepository(db)
    use_case = CreateBudget(repository)

    try:
        return use_case.execute(
            current_user.id,
            data.category_id,
            data.monthly_limit,
            data.month,
            data.year,
        )
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="A budget already exists for this category and month",
        )


@router.get("/", response_model=list[BudgetResponse])
def get_budgets(
    month: int | None = None,
    year: int | None = None,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    today = date.today()
    month = month or today.month
    year = year or today.year

    repository = SQLAlchemyBudgetRepository(db)
    use_case = GetBudgets(repository)

    return use_case.execute(current_user.id, month, year)


@router.put("/{budget_id}", response_model=BudgetResponse)
def update_budget(
    budget_id: UUID,
    data: BudgetUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    repository = SQLAlchemyBudgetRepository(db)
    existing = repository.get_by_id(budget_id, current_user.id)

    if not existing:
        raise HTTPException(status_code=404, detail="Budget not found")

    category = db.query(CategoryModel).filter(
        CategoryModel.id == str(data.category_id),
        CategoryModel.user_id == str(current_user.id),
    ).first()

    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    updated = Budget(
        id=existing.id,
        user_id=existing.user_id,
        category_id=data.category_id,
        monthly_limit=data.monthly_limit,
        month=data.month,
        year=data.year,
    )

    try:
        return UpdateBudget(repository).execute(updated)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="A budget already exists for this category and month",
        )


@router.delete("/{budget_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_budget(
    budget_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    repository = SQLAlchemyBudgetRepository(db)
    deleted = DeleteBudget(repository).execute(budget_id, current_user.id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Budget not found")
