"""Health check endpoints for service availability monitoring."""

from typing import Dict

from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health", summary="Check API health")
def health_check() -> Dict[str, str]:
    """Returns basic liveness status for the backend service.

    Args:
        None.

    Returns:
        Dict[str, str]: Service health status payload.
    """
    return {"status": "ok"}
