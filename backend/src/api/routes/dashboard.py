from datetime import date

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.dependencies.database import get_db
from src.api.dependencies.auth import get_current_user
from decimal import Decimal
from sqlalchemy import func

from src.adapters.persistence.income_model import IncomeModel
from src.adapters.persistence.expense_model import ExpenseModel
from src.adapters.persistence.balance_adjustment_model import BalanceAdjustmentModel

from datetime import date
from sqlalchemy import and_
from src.adapters.persistence.budget_model import BudgetModel
from src.adapters.persistence.category_model import CategoryModel

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/summary")
def get_dashboard_summary(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    today = date.today()
    total_income = (
        db.query(func.coalesce(func.sum(IncomeModel.amount), 0))
        .filter(IncomeModel.user_id == str(current_user.id))
        .scalar()
    )
    total_adjustments = (
        db.query(func.coalesce(func.sum(BalanceAdjustmentModel.amount), 0))
        .filter(BalanceAdjustmentModel.user_id == str(current_user.id))
        .scalar()
    )
    total_expenses = (
        db.query(func.coalesce(func.sum(ExpenseModel.amount), 0))
        .filter(ExpenseModel.user_id == str(current_user.id))
        .scalar()
    )
    month_start = today.replace(day=1)

    monthly_income = (
        db.query(func.coalesce(func.sum(IncomeModel.amount), 0))
        .filter(
            IncomeModel.user_id == str(current_user.id),
            IncomeModel.income_date >= month_start,
            IncomeModel.income_date <= today,
        )
        .scalar()
    )
    monthly_expenses = (
        db.query(func.coalesce(func.sum(ExpenseModel.amount), 0))
        .filter(
            ExpenseModel.user_id == str(current_user.id),
            ExpenseModel.expense_date >= month_start,
            ExpenseModel.expense_date <= today,
        )
        .scalar()
    )
    available_balance = (
        total_income
        + total_adjustments
        - total_expenses
    )

    total_savings = available_balance
    return {
        "available_balance": str(available_balance),
        "monthly_income": str(monthly_income),
        "monthly_expenses": str(monthly_expenses),
        "total_savings": str(total_savings),
    }

@router.get("/monthly-spending")
def get_monthly_spending(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    from datetime import date
    from sqlalchemy import extract

    today = date.today()
    current_month = today.month
    current_year = today.year

    results = (
        db.query(
            extract("year", ExpenseModel.expense_date).label("year"),
            extract("month", ExpenseModel.expense_date).label("month"),
            func.sum(ExpenseModel.amount).label("amount"),
        )
        .filter(
            ExpenseModel.user_id == str(current_user.id),
            ExpenseModel.expense_date >= date(
                current_year - 1,
                current_month,
                1,
            ),
            ExpenseModel.expense_date <= today,
        )
        .group_by(
            extract("year", ExpenseModel.expense_date),
            extract("month", ExpenseModel.expense_date),
        )
        .all()
    )

    spending_lookup = {
        (int(row.year), int(row.month)): float(row.amount)
        for row in results
    }

    monthly_data = []

    for offset in range(11, -1, -1):
        month_number = current_month - offset
        year = current_year

        while month_number <= 0:
            month_number += 12
            year -= 1

        monthly_data.append({
            "year": year,
            "month": date(year, month_number, 1).strftime("%b"),
            "amount": spending_lookup.get((year, month_number), 0),
        })

    return monthly_data


@router.get("/category-breakdown")
def get_category_breakdown(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    from datetime import date
    from src.adapters.persistence.category_model import CategoryModel

    today = date.today()
    month_start = today.replace(day=1)

    results = (
        db.query(
            CategoryModel.name.label("name"),
            func.sum(ExpenseModel.amount).label("amount"),
        )
        .join(
            ExpenseModel,
            ExpenseModel.category_id == CategoryModel.id,
        )
        .filter(
            ExpenseModel.user_id == str(current_user.id),
            CategoryModel.user_id == str(current_user.id),
            ExpenseModel.expense_date >= month_start,
            ExpenseModel.expense_date <= today,
        )
        .group_by(CategoryModel.id, CategoryModel.name)
        .all()
    )

    colors = [
        "#22d3ee",
        "#818cf8",
        "#a78bfa",
        "#f472b6",
        "#34d399",
        "#fbbf24",
        "#fb7185",
        "#60a5fa",
    ]

    return [
        {
            "name": row.name,
            "amount": float(row.amount),
            "color": colors[index % len(colors)],
        }
        for index, row in enumerate(results)
    ]


@router.get("/budget-overview")
def get_budget_overview(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    today = date.today()
    month_start = today.replace(day=1)

    results = (
        db.query(
            CategoryModel.name.label("category"),
            BudgetModel.monthly_limit.label("limit"),
            func.coalesce(func.sum(ExpenseModel.amount), 0).label("spent"),
        )
        .join(
            CategoryModel,
            and_(
                CategoryModel.id == BudgetModel.category_id,
                CategoryModel.user_id == BudgetModel.user_id,
            ),
        )
        .outerjoin(
            ExpenseModel,
            and_(
                ExpenseModel.category_id == BudgetModel.category_id,
                ExpenseModel.user_id == BudgetModel.user_id,
                ExpenseModel.expense_date >= month_start,
                ExpenseModel.expense_date <= today,
            ),
        )
        .filter(
            BudgetModel.user_id == str(current_user.id),
            BudgetModel.month == today.month,
            BudgetModel.year == today.year,
        )
        .group_by(
            CategoryModel.name,
            BudgetModel.id,
            BudgetModel.monthly_limit,
        )
        .all()
    )

    return [
        {
            "category": row.category,
            "spent": str(row.spent),
            "limit": str(row.limit),
        }
        for row in results
    ]
