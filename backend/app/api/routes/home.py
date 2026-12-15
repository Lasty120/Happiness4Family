"""API routes serving landing page summary data."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.home import HomeSummaryResponse
from app.services.home_service import HomeService

router = APIRouter(prefix="/home", tags=["home"])


@router.get("/summary", response_model=HomeSummaryResponse, summary="Get landing page summary")
def get_home_summary(
    selected_count: int = Query(default=1, ge=0),
    db: Session = Depends(get_db),
) -> HomeSummaryResponse:
    """Returns landing page counts and service availability metadata.

    Args:
        selected_count (int): Client-selected services count override for header display.
        db (Session): Scoped SQLAlchemy session dependency.

    Returns:
        HomeSummaryResponse: Aggregated summary metrics for the home view.
    """
    service = HomeService(db)
    return service.get_summary(selected_count=selected_count)
