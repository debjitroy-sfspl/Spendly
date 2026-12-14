from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from src.adapters.persistence.database import get_db
from src.adapters.persistence.balance_adjustment_repository import (
    SQLAlchemyBalanceAdjustmentRepository,
)
from src.api.dependencies.auth import get_current_user
from src.api.schemas.balance_adjustment import (
    BalanceAdjustmentCreateRequest,
    BalanceAdjustmentUpdateRequest,
    BalanceAdjustmentResponse,
)
from src.application.use_cases.balance_adjustment.add_balance_adjustment import (
    AddBalanceAdjustment,
)
from src.application.use_cases.balance_adjustment.get_balance_adjustment import (
    GetUserBalanceAdjustments,
    GetBalanceAdjustmentsByDateRange,
)
from src.application.use_cases.balance_adjustment.get_balance_adjustment_by_id import (
    GetBalanceAdjustmentById,
)
from src.application.use_cases.balance_adjustment.update_balance_adjustment import (
    UpdateBalanceAdjustment,
)
from src.application.use_cases.balance_adjustment.delete_balance_adjustment import (
    DeleteBalanceAdjustment,
)

router = APIRouter(
    prefix="/balance-adjustments",
    tags=["Balance Adjustments"],
)


@router.post(
    "/",
    response_model=BalanceAdjustmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_balance_adjustment(
    request: BalanceAdjustmentCreateRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    repository = SQLAlchemyBalanceAdjustmentRepository(db)
    use_case = AddBalanceAdjustment(repository)

    try:
        return use_case.execute(
            user_id=current_user.id,
            amount=request.amount,
            adjustment_date=request.adjustment_date,
            note=request.note,
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@router.get(
    "/",
    response_model=list[BalanceAdjustmentResponse],
)
def get_balance_adjustments(
    start_date: date | None = Query(default=None),
    end_date: date | None = Query(default=None),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    repository = SQLAlchemyBalanceAdjustmentRepository(db)

    if start_date is not None and end_date is not None:
        use_case = GetBalanceAdjustmentsByDateRange(repository)

        try:
            return use_case.execute(
                user_id=current_user.id,
                start_date=start_date,
                end_date=end_date,
            )
        except ValueError as error:
            raise HTTPException(status_code=400, detail=str(error))

    if start_date is not None or end_date is not None:
        raise HTTPException(
            status_code=400,
            detail="Both start_date and end_date are required for date filtering",
        )

    use_case = GetUserBalanceAdjustments(repository)
    return use_case.execute(current_user.id)


@router.get(
    "/{adjustment_id}",
    response_model=BalanceAdjustmentResponse,
)
def get_balance_adjustment(
    adjustment_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    repository = SQLAlchemyBalanceAdjustmentRepository(db)
    use_case = GetBalanceAdjustmentById(repository)

    adjustment = use_case.execute(adjustment_id, current_user.id)

    if not adjustment:
        raise HTTPException(
            status_code=404,
            detail="Balance adjustment not found",
        )

    return adjustment


@router.put(
    "/{adjustment_id}",
    response_model=BalanceAdjustmentResponse,
)
def update_balance_adjustment(
    adjustment_id: UUID,
    request: BalanceAdjustmentUpdateRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    repository = SQLAlchemyBalanceAdjustmentRepository(db)
    use_case = UpdateBalanceAdjustment(repository)

    try:
        adjustment = use_case.execute(
            adjustment_id=adjustment_id,
            user_id=current_user.id,
            amount=request.amount,
            adjustment_date=request.adjustment_date,
            note=request.note,
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    if not adjustment:
        raise HTTPException(
            status_code=404,
            detail="Balance adjustment not found",
        )

    return adjustment


@router.delete(
    "/{adjustment_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_balance_adjustment(
    adjustment_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    repository = SQLAlchemyBalanceAdjustmentRepository(db)
    use_case = DeleteBalanceAdjustment(repository)

    deleted = use_case.execute(adjustment_id, current_user.id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Balance adjustment not found",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)