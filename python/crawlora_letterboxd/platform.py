"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class LetterboxdClient(CrawloraClient):
    """Synchronous Letterboxd API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-letterboxd-python/0.1.0')
        super().__init__(*args, **kwargs)

    def film(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-film', params, response_type=response_type, timeout=timeout, headers=headers)

    def film_members(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-film-members', params, response_type=response_type, timeout=timeout, headers=headers)

    def film_rating_histogram(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-film-rating-histogram', params, response_type=response_type, timeout=timeout, headers=headers)

    def film_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-film-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def film_similar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-film-similar', params, response_type=response_type, timeout=timeout, headers=headers)

    def films(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-films', params, response_type=response_type, timeout=timeout, headers=headers)

    def films_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-films-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def lists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-lists', params, response_type=response_type, timeout=timeout, headers=headers)

    def member(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-member', params, response_type=response_type, timeout=timeout, headers=headers)

    def member_diary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-member-diary', params, response_type=response_type, timeout=timeout, headers=headers)

    def member_film_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-member-film-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    def member_films(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-member-films', params, response_type=response_type, timeout=timeout, headers=headers)

    def member_followers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-member-followers', params, response_type=response_type, timeout=timeout, headers=headers)

    def member_following(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-member-following', params, response_type=response_type, timeout=timeout, headers=headers)

    def member_lists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-member-lists', params, response_type=response_type, timeout=timeout, headers=headers)

    def member_watchlist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-member-watchlist', params, response_type=response_type, timeout=timeout, headers=headers)

    def options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def person(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-person', params, response_type=response_type, timeout=timeout, headers=headers)

    def popular(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-popular', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('letterboxd-search', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncLetterboxdClient(AsyncCrawloraClient):
    """Asynchronous Letterboxd API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-letterboxd-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def film(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-film', params, response_type=response_type, timeout=timeout, headers=headers)

    async def film_members(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-film-members', params, response_type=response_type, timeout=timeout, headers=headers)

    async def film_rating_histogram(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-film-rating-histogram', params, response_type=response_type, timeout=timeout, headers=headers)

    async def film_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-film-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def film_similar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-film-similar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def films(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-films', params, response_type=response_type, timeout=timeout, headers=headers)

    async def films_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-films-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def lists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-lists', params, response_type=response_type, timeout=timeout, headers=headers)

    async def member(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-member', params, response_type=response_type, timeout=timeout, headers=headers)

    async def member_diary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-member-diary', params, response_type=response_type, timeout=timeout, headers=headers)

    async def member_film_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-member-film-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    async def member_films(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-member-films', params, response_type=response_type, timeout=timeout, headers=headers)

    async def member_followers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-member-followers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def member_following(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-member-following', params, response_type=response_type, timeout=timeout, headers=headers)

    async def member_lists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-member-lists', params, response_type=response_type, timeout=timeout, headers=headers)

    async def member_watchlist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-member-watchlist', params, response_type=response_type, timeout=timeout, headers=headers)

    async def options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def person(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-person', params, response_type=response_type, timeout=timeout, headers=headers)

    async def popular(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-popular', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('letterboxd-search', params, response_type=response_type, timeout=timeout, headers=headers)
