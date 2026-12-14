from fastapi import APIRouter, Depends, status, Response, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from src.adapters.persistence.category_repository import SQLAlchemyCategoryRepository
from src.api.dependencies.auth import get_current_user
from src.api.dependencies.database import get_db
from src.api.schemas.category import CategoryCreate, CategoryResponse
from src.application.use_cases.create_category import CreateCategory
from src.application.use_cases.get_all_categories import GetAllCategories
from uuid import UUID
from src.application.use_cases.get_category import GetCategory
from src.application.use_cases.update_category import UpdateCategory
from src.application.use_cases.delete_category import DeleteCategory

router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)

@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_category(
    category_data: CategoryCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    category_repository = SQLAlchemyCategoryRepository(db)

    use_case = CreateCategory(category_repository)

    try:
        return use_case.execute(
            user_id=current_user.id,
            name=category_data.name,
            description=category_data.description,
        )
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A category with this name already exists",
        )

@router.get(
    "/",
    response_model=list[CategoryResponse],
)
def get_all_categories(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    category_repository = SQLAlchemyCategoryRepository(db)

    use_case = GetAllCategories(category_repository)

    return use_case.execute(user_id=current_user.id)

@router.get(
    "/{category_id}",
    response_model=CategoryResponse,
)
def get_category(
    category_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    category_repository = SQLAlchemyCategoryRepository(db)

    use_case = GetCategory(category_repository)

    category = use_case.execute(
        category_id=category_id,
        user_id=current_user.id,
    )

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )

    return category

@router.put(
    "/{category_id}",
    response_model=CategoryResponse,
)

def update_category(
    category_id: UUID,
    category_data: CategoryCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    category_repository = SQLAlchemyCategoryRepository(db)

    use_case = UpdateCategory(category_repository)

    category = use_case.execute(
        category_id=category_id,
        user_id=current_user.id,
        name=category_data.name,
        description=category_data.description,
    )

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )

    return category

@router.delete(
    "/{category_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)


def delete_category(
    category_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    category_repository = SQLAlchemyCategoryRepository(db)

    use_case = DeleteCategory(category_repository)

    try:
        deleted = use_case.execute(
            category_id=category_id,
            user_id=current_user.id,
        )
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete a category that is used by expenses",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)