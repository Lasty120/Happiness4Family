"""Pydantic schemas for home landing page summary data."""

from pydantic import BaseModel


class HomeSummaryResponse(BaseModel):
    """Summary payload served to the landing page header and hero section."""

    brand_name: str
    selected_count: int
    available_services_count: int
    registered_families_count: int
