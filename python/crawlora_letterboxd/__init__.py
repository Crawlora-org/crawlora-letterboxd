"""Typed Letterboxd client for the Crawlora hosted API."""

from .platform import LetterboxdClient, AsyncLetterboxdClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LetterboxdClient
AsyncClient = AsyncLetterboxdClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Letterboxd'
PLATFORM = 'letterboxd'
CONTRACT_REVISION = 'sha256:a23eb4a52cf212ae6a1c6d2e5a8b61dfc5e0e0c2cddba1ffb3bd60c905ccd230'

__all__ = [
    "LetterboxdClient", "AsyncLetterboxdClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
