"""Custom domain exception types for service and validation layers."""


class DomainError(Exception):
    """Base exception for application domain errors."""

    def __init__(self, message: str, status_code: int = 400) -> None:
        """Initializes a domain error with an HTTP-friendly status code.

        Args:
            message (str): Human-readable description of the error.
            status_code (int): Associated HTTP status code for API mapping.

        Returns:
            None.
        """
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class InvalidPayloadError(DomainError):
    """Raised when incoming request data fails domain validation."""

    def __init__(self, message: str) -> None:
        """Initializes an invalid payload exception with HTTP 422 status.

        Args:
            message (str): Validation failure detail.

        Returns:
            None.
        """
        super().__init__(message=message, status_code=422)


class DuplicateUserError(DomainError):
    """Raised when a user with the same email or ID already exists."""

    def __init__(self, message: str) -> None:
        """Initializes a duplicate resource exception with HTTP 409 status.

        Args:
            message (str): Conflict description for the caller.

        Returns:
            None.
        """
        super().__init__(message=message, status_code=409)


class ResourceNotFoundError(DomainError):
    """Raised when a requested entity does not exist in storage."""

    def __init__(self, message: str) -> None:
        """Initializes a not-found exception with HTTP 404 status.

        Args:
            message (str): Missing resource description.

        Returns:
            None.
        """
        super().__init__(message=message, status_code=404)
