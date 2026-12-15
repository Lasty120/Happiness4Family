"""Database engine, session factory, and declarative base configuration."""

import logging
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import get_settings

logger = logging.getLogger(__name__)


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy ORM models."""


settings = get_settings()
engine = create_engine(settings.database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """Yields a scoped SQLAlchemy session and closes it after the request.

    Args:
        None.

    Yields:
        Session: Active SQLAlchemy database session.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """Creates database tables defined by SQLAlchemy metadata if missing.

    Args:
        None.

    Returns:
        None.
    """
    # Import models inside init_db so metadata registers all tables before create_all.
    from app.models import service, user  # noqa: F401

    logger.info("Initializing database schema.")
    Base.metadata.create_all(bind=engine)
