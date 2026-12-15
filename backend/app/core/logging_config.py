"""Centralized logging configuration using Python's standard logging module."""

import logging
import sys


def configure_logging(level: str = "INFO") -> None:
    """Configures root application logging format and stream handler.

    Args:
        level (str): Logging verbosity level name (e.g., INFO, DEBUG, WARNING).

    Returns:
        None.
    """
    numeric_level = getattr(logging, level.upper(), logging.INFO)
    logging.basicConfig(
        level=numeric_level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[logging.StreamHandler(sys.stdout)],
        force=True,
    )
