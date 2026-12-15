"""Repository layer for SupportService database operations."""

from typing import Iterable, Mapping

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.service import SupportService


class ServiceRepository:
    """Encapsulates persistence queries for SupportService records."""

    def __init__(self, db: Session) -> None:
        """Initializes the repository with an active SQLAlchemy session.

        Args:
            db (Session): Scoped SQLAlchemy session.

        Returns:
            None.
        """
        self._db = db

    def count_active(self) -> int:
        """Counts all currently active support services.

        Args:
            None.

        Returns:
            int: Number of active support service records.
        """
        stmt = select(func.count()).select_from(SupportService).where(
            SupportService.is_active.is_(True)
        )
        return int(self._db.scalar(stmt) or 0)

    def seed_defaults_if_empty(self, items: Iterable[Mapping[str, str]]) -> int:
        """Inserts default support services when the catalog table is empty.

        Args:
            items (Iterable[Mapping[str, str]]): Default service definitions containing
                slug, title, category, and description.

        Returns:
            int: Number of inserted records (0 if table already had rows).
        """
        existing_count = int(
            self._db.scalar(select(func.count()).select_from(SupportService)) or 0
        )
        if existing_count > 0:
            return 0

        created = [
            SupportService(
                slug=item["slug"],
                title=item["title"],
                category=item["category"],
                description=item["description"],
                is_active=True,
            )
            for item in items
        ]
        self._db.add_all(created)
        self._db.commit()
        return len(created)
