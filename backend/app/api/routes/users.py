"""API routes for user registration and lookup."""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new family or guardian account",
)
def register_user(
    payload: UserCreate,
    db: Session = Depends(get_db),
) -> UserResponse:
    """Creates a new registered user from form input.

    Args:
        payload (UserCreate): Validated registration payload containing full_name,
            email, phone_number, and identification_number.
        db (Session): Scoped SQLAlchemy session dependency.

    Returns:
        UserResponse: Created user record serialized for the client.
    """
    service = UserService(db)
    user = service.register_user(payload)
    return UserResponse.model_validate(user)


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get registered user profile by ID",
)
def get_user_by_id(
    user_id: int,
    db: Session = Depends(get_db),
) -> UserResponse:
    """Retrieves an existing user profile by primary key ID.

    Args:
        user_id (int): Target user identifier.
        db (Session): Scoped SQLAlchemy session dependency.

    Returns:
        UserResponse: Serialized user profile data.
    """
    service = UserService(db)
    user = service.get_user(user_id)
    return UserResponse.model_validate(user)
