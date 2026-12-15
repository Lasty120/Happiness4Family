"""Business logic service for landing page summary metrics."""

import logging
from typing import Dict, List

from sqlalchemy.orm import Session

from app.repositories.service_repository import ServiceRepository
from app.repositories.user_repository import UserRepository
from app.schemas.home import HomeSummaryResponse

logger = logging.getLogger(__name__)

DEFAULT_SUPPORT_SERVICES: List[Dict[str, str]] = [
    {
        "slug": "large-family-allowance",
        "title": "Пособие для многодетных семей",
        "category": "Финансовая поддержка",
        "description": "Ежемесячная социальная выплата для семей с тремя и более детьми.",
    },
    {
        "slug": "guardian-aid",
        "title": "Поддержка опекунов и попечителей",
        "category": "Социальная защита",
        "description": "Комплексная помощь опекунам в сложных жизненных обстоятельствах.",
    },
    {
        "slug": "humanitarian-kit",
        "title": "Продуктовый и вещевой набор",
        "category": "Гуманитарная помощь",
        "description": "Адресная выдача товаров первой необходимости и школьных принадлежностей.",
    },
]


class HomeService:
    """Provides summary data for the landing page header and hero metrics."""

    def __init__(self, db: Session) -> None:
        """Initializes HomeService with required repositories.

        Args:
            db (Session): Scoped SQLAlchemy session.

        Returns:
            None.
        """
        self._service_repo = ServiceRepository(db)
        self._user_repo = UserRepository(db)

    def ensure_default_services(self) -> int:
        """Seeds initial support service entries if catalog is currently empty.

        Args:
            None.

        Returns:
            int: Count of newly seeded services.
        """
        seeded = self._service_repo.seed_defaults_if_empty(DEFAULT_SUPPORT_SERVICES)
        if seeded > 0:
            logger.info("Seeded %d default support services.", seeded)
        return seeded

    def get_summary(self, selected_count: int = 1) -> HomeSummaryResponse:
        """Builds landing page summary data from database counts.

        Args:
            selected_count (int): Current count of selected services for the header badge.

        Returns:
            HomeSummaryResponse: Serialized landing page summary payload.
        """
        available_services = self._service_repo.count_active()
        registered_families = self._user_repo.count_all()
        return HomeSummaryResponse(
            brand_name="Happiness 4 Family",
            selected_count=max(0, selected_count),
            available_services_count=available_services,
            registered_families_count=registered_families,
        )
