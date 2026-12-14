
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from src.adapters.persistence.expense_repository import SQLAlchemyExpenseRepository

from src.api.dependencies.auth import get_current_user
from src.api.dependencies.database import get_db
from src.api.schemas.expense import (
    ExpenseCreate,
    ExpenseUpdate,
    ExpenseResponse,
)

from src.application.use_cases.expenses.create_expense import CreateExpense
from src.application.use_cases.expenses.get_all_expenses import GetAllExpenses
from src.application.use_cases.expenses.get_expense_by_id import GetExpenseById
from src.application.use_cases.expenses.update_expense import UpdateExpense
from src.application.use_cases.expenses.delete_expense import DeleteExpense


router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"],
)


# CREATE EXPENSE
@router.post(
    "/",
    response_model=ExpenseResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_expense(
    expense_data: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    expense_repository = SQLAlchemyExpenseRepository(db)
    use_case = CreateExpense(expense_repository)

    try:
        return use_case.execute(
            user_id=current_user.id,
            category_id=expense_data.category_id,
            amount=expense_data.amount,
            expense_date=expense_data.expense_date,
            note=expense_data.note,
        )
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )


# GET ALL EXPENSES
@router.get(
    "/",
    response_model=list[ExpenseResponse],
)
def get_all_expenses(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    expense_repository = SQLAlchemyExpenseRepository(db)
    use_case = GetAllExpenses(expense_repository)

    return use_case.execute(user_id=current_user.id)


# GET EXPENSE BY ID
@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse,
)
def get_expense(
    expense_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    expense_repository = SQLAlchemyExpenseRepository(db)
    use_case = GetExpenseById(expense_repository)

    expense = use_case.execute(
        expense_id=expense_id,
        user_id=current_user.id,
    )

    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found",
        )

    return expense


# UPDATE EXPENSE
@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse,
)
def update_expense(
    expense_id: UUID,
    expense_data: ExpenseUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    expense_repository = SQLAlchemyExpenseRepository(db)
    use_case = UpdateExpense(expense_repository)

    try:
        expense = use_case.execute(
            expense_id=expense_id,
            user_id=current_user.id,
            category_id=expense_data.category_id,
            amount=expense_data.amount,
            expense_date=expense_data.expense_date,
            note=expense_data.note,
        )
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )

    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found",
        )

    return expense


# DELETE EXPENSE
@router.delete(
    "/{expense_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_expense(
    expense_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    expense_repository = SQLAlchemyExpenseRepository(db)
    use_case = DeleteExpense(expense_repository)

    deleted = use_case.execute(
        expense_id=expense_id,
        user_id=current_user.id,
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
