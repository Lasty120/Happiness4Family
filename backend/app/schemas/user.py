"""Pydantic schemas for user registration and profile responses."""

from datetime import datetime
import re

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class UserCreate(BaseModel):
    """Request schema for creating a new registered user."""

    full_name: str = Field(..., min_length=2, max_length=160)
    email: EmailStr
    phone_number: str = Field(..., min_length=7, max_length=32)
    identification_number: str = Field(..., min_length=6, max_length=32)

    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, value: str) -> str:
        """Normalizes whitespace and validates non-empty full name.

        Args:
            value (str): Raw full name provided by the client.

        Returns:
            str: Trimmed full name with collapsed internal whitespace.

        Raises:
            ValueError: If the normalized name is shorter than 2 characters.
        """
        normalized = " ".join(value.split())
        if len(normalized) < 2:
            raise ValueError("Full name must contain at least 2 characters.")
        return normalized

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: EmailStr) -> str:
        """Normalizes email address to lowercase trimmed string.

        Args:
            value (EmailStr): Validated email input.

        Returns:
            str: Lowercased, trimmed email address.
        """
        return str(value).strip().lower()

    @field_validator("phone_number")
    @classmethod
    def validate_phone_number(cls, value: str) -> str:
        """Validates phone format and strips surrounding whitespace.

        Args:
            value (str): Raw phone number input.

        Returns:
            str: Cleaned phone number string.

        Raises:
            ValueError: If the phone contains fewer than 7 digits or invalid symbols.
        """
        cleaned = value.strip()
        if not re.fullmatch(r"[+\d\s().-]+", cleaned):
            raise ValueError("Phone number contains unsupported characters.")
        digits_only = re.sub(r"\D", "", cleaned)
        if len(digits_only) < 7 or len(digits_only) > 15:
            raise ValueError("Phone number must contain between 7 and 15 digits.")
        return cleaned

    @field_validator("identification_number")
    @classmethod
    def validate_identification_number(cls, value: str) -> str:
        """Validates and normalizes national ID / IIN string.

        Args:
            value (str): Raw identification number string.

        Returns:
            str: Uppercased alphanumeric identification number without surrounding spaces.

        Raises:
            ValueError: If identification number contains invalid characters or length.
        """
        cleaned = value.strip().upper()
        if not re.fullmatch(r"[A-Z0-9-]+", cleaned):
            raise ValueError(
                "Identification number must contain only letters, digits, or hyphens."
            )
        if len(cleaned) < 6:
            raise ValueError("Identification number must be at least 6 characters long.")
        return cleaned


class UserResponse(BaseModel):
    """Response schema representing a registered user."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: str
    phone_number: str
    identification_number: str
    created_at: datetime
