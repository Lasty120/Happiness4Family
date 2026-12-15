"""Repository layer for User database operations."""

from typing import Optional

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    """Encapsulates persistence operations for the User model."""

    def __init__(self, db: Session) -> None:
        """Initializes the repository with an active SQLAlchemy session.

        Args:
            db (Session): Scoped SQLAlchemy session.

        Returns:
            None.
        """
        self._db = db

    def get_by_id(self, user_id: int) -> Optional[User]:
        """Fetches a user record by primary key ID.

        Args:
            user_id (int): Unique user identifier.

        Returns:
            Optional[User]: Matching User instance or None if not found.
        """
        stmt = select(User).where(User.id == user_id)
        return self._db.scalar(stmt)

    def get_by_email(self, email: str) -> Optional[User]:
        """Fetches a user record by normalized email address.

        Args:
            email (str): Lowercase trimmed email address.

        Returns:
            Optional[User]: Matching User instance or None if not found.
        """
        stmt = select(User).where(User.email == email)
        return self._db.scalar(stmt)

    def get_by_identification_number(self, identification_number: str) -> Optional[User]:
        """Fetches a user record by identification number.

        Args:
            identification_number (str): Normalized national ID or IIN string.

        Returns:
            Optional[User]: Matching User instance or None if not found.
        """
        stmt = select(User).where(User.identification_number == identification_number)
        return self._db.scalar(stmt)

    def count_all(self) -> int:
        """Counts total registered users in the database.

        Args:
            None.

        Returns:
            int: Total number of registered user rows.
        """
        stmt = select(func.count()).select_from(User)
        return int(self._db.scalar(stmt) or 0)

    def create(
        self,
        full_name: str,
        email: str,
        phone_number: str,
        identification_number: str,
    ) -> User:
        """Persists a new user record in the database.

        Args:
            full_name (str): User full name.
            email (str): Normalized user email address.
            phone_number (str): Contact phone number.
            identification_number (str): Normalized identification number.

        Returns:
            User: Newly created and refreshed User ORM instance.
        """
        user = User(
            full_name=full_name,
            email=email,
            phone_number=phone_number,
            identification_number=identification_number,
        )
        self._db.add(user)
        self._db.commit()
        self._db.refresh(user)
        return user
