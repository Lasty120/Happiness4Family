"""FastAPI application entry point and middleware/lifespan wiring."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from app.api.routes import health, home, users
from app.core.config import get_settings
from app.core.exceptions import DomainError
from app.core.logging_config import configure_logging
from app.db.session import SessionLocal, init_db
from app.services.home_service import HomeService

settings = get_settings()
configure_logging(settings.log_level)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Runs startup database initialization and initial data seeding.

    Args:
        _ (FastAPI): FastAPI application instance.

    Yields:
        None: Control returns to FastAPI for the application lifetime.
    """
    try:
        init_db()
        with SessionLocal() as db:
            HomeService(db).ensure_default_services()
    except SQLAlchemyError as exc:
        logger.error(
            "Database initialization failed on startup; check PostgreSQL connection: %s",
            exc,
        )
    yield


def create_application() -> FastAPI:
    """Constructs and configures the FastAPI application instance.

    Args:
        None.

    Returns:
        FastAPI: Configured FastAPI application with routers and exception handlers.
    """
    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        lifespan=lifespan,
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @application.exception_handler(DomainError)
    async def domain_error_handler(_: Request, exc: DomainError) -> JSONResponse:
        """Maps domain-level exceptions into structured JSON HTTP responses.

        Args:
            _ (Request): Incoming FastAPI request object.
            exc (DomainError): Raised domain exception instance.

        Returns:
            JSONResponse: Error payload with matching HTTP status code.
        """
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.message},
        )

    api_prefix = "/api/v1"
    application.include_router(health.router, prefix=api_prefix)
    application.include_router(home.router, prefix=api_prefix)
    application.include_router(users.router, prefix=api_prefix)

    return application


app = create_application()
