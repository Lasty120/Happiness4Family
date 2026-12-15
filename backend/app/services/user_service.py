"""Business logic service for user registration and retrieval."""

import logging

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import DuplicateUserError, ResourceNotFoundError
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate

logger = logging.getLogger(__name__)


class UserService:
    """Coordinates validation, duplicate detection, and persistence for users."""

    def __init__(self, db: Session) -> None:
        """Initializes the service with a UserRepository bound to the session.

        Args:
            db (Session): Scoped SQLAlchemy session.

        Returns:
            None.
        """
        self._db = db
        self._repository = UserRepository(db)

    def register_user(self, payload: UserCreate) -> User:
        """Registers a new user after enforcing uniqueness constraints.

        Args:
            payload (UserCreate): Validated user registration payload.

        Returns:
            User: Persisted User ORM entity.

        Raises:
            DuplicateUserError: If email or identification_number is already registered.
        """
        if self._repository.get_by_email(payload.email) is not None:
            logger.warning("Registration rejected due to duplicate email: %s", payload.email)
            raise DuplicateUserError(
                "Пользователь с таким E-mail уже зарегистрирован."
            )

        if (
            self._repository.get_by_identification_number(payload.identification_number)
            is not None
        ):
            logger.warning(
                "Registration rejected due to duplicate identification number."
            )
            raise DuplicateUserError(
                "Пользователь с таким номером документа (ИИН) уже зарегистрирован."
            )

        try:
            user = self._repository.create(
                full_name=payload.full_name,
                email=payload.email,
                phone_number=payload.phone_number,
                identification_number=payload.identification_number,
            )
        except IntegrityError as exc:
            self._db.rollback()
            logger.exception("Database integrity error during user registration.")
            raise DuplicateUserError(
                "Пользователь с такими данными уже существует."
            ) from exc

        logger.info("Registered new user id=%s email=%s", user.id, user.email)
        return user

    def get_user(self, user_id: int) -> User:
        """Retrieves an existing user by ID.

        Args:
            user_id (int): Primary key of the requested user.

        Returns:
            User: Matching User ORM entity.

        Raises:
            ResourceNotFoundError: If no user exists with the given ID.
        """
        user = self._repository.get_by_id(user_id)
        if user is None:
            logger.info("User lookup failed for id=%s", user_id)
            raise ResourceNotFoundError(f"Пользователь с id={user_id} не найден.")
        return user
