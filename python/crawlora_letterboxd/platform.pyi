from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelLetterboxdSearchResponseDoc = TypedDict('ModelLetterboxdSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdSearchResponse = TypedDict('ModelLetterboxdSearchResponse', {
    'query': NotRequired[str],
    'results': NotRequired[list[ModelLetterboxdSearchResult]],
    'source_url': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelLetterboxdSearchResult = TypedDict('ModelLetterboxdSearchResult', {
    'owner': NotRequired[str],
    'role': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'uri': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelLetterboxdPopularResponseDoc = TypedDict('ModelLetterboxdPopularResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdPopularResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdPopularResponse = TypedDict('ModelLetterboxdPopularResponse', {
    'decade': NotRequired[str],
    'films': NotRequired[list[ModelLetterboxdFilmRef]],
    'genre': NotRequired[str],
    'period': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelLetterboxdFilmRef = TypedDict('ModelLetterboxdFilmRef', {
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelLetterboxdPersonResponseDoc = TypedDict('ModelLetterboxdPersonResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdPersonResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdPersonResponse = TypedDict('ModelLetterboxdPersonResponse', {
    'films': NotRequired[list[ModelLetterboxdFilmRef]],
    'name': NotRequired[str],
    'role': NotRequired[str],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelLetterboxdOptionsResponseDoc = TypedDict('ModelLetterboxdOptionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdOptionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdOptionsResponse = TypedDict('ModelLetterboxdOptionsResponse', {
    'film_members': NotRequired[ModelLetterboxdFilmMembersOptions],
    'reviews': NotRequired[ModelLetterboxdReviewsOptions],
}, total=False)

ModelLetterboxdReviewsOptions = TypedDict('ModelLetterboxdReviewsOptions', {
    'default_sort': NotRequired[str],
    'page_size': NotRequired[int],
    'rating_none': NotRequired[str],
    'rating_range': NotRequired[str],
    'rating_values': NotRequired[list[str]],
    'sorts': NotRequired[list[str]],
}, total=False)

ModelLetterboxdFilmMembersOptions = TypedDict('ModelLetterboxdFilmMembersOptions', {
    'default_sort': NotRequired[str],
    'page_size': NotRequired[int],
    'rating_none': NotRequired[str],
    'rating_range': NotRequired[str],
    'rating_types': NotRequired[list[str]],
    'rating_values': NotRequired[list[str]],
    'sorts_by_type': NotRequired[dict[str, list[str]]],
    'types': NotRequired[list[str]],
}, total=False)

ModelLetterboxdMemberWatchlistResponseDoc = TypedDict('ModelLetterboxdMemberWatchlistResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdMemberWatchlistResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdMemberWatchlistResponse = TypedDict('ModelLetterboxdMemberWatchlistResponse', {
    'display_name': NotRequired[str],
    'films': NotRequired[list[ModelLetterboxdWatchlistFilm]],
    'has_next_page': NotRequired[bool],
    'page': NotRequired[int],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'username': NotRequired[str],
}, total=False)

ModelLetterboxdWatchlistFilm = TypedDict('ModelLetterboxdWatchlistFilm', {
    'film_id': NotRequired[int],
    'lid': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'uri': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelLetterboxdMemberListsResponseDoc = TypedDict('ModelLetterboxdMemberListsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdMemberListsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdMemberListsResponse = TypedDict('ModelLetterboxdMemberListsResponse', {
    'display_name': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'lists': NotRequired[list[ModelLetterboxdListSummary]],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelLetterboxdListSummary = TypedDict('ModelLetterboxdListSummary', {
    'comments': NotRequired[str],
    'description': NotRequired[str],
    'film_count': NotRequired[int],
    'id': NotRequired[int],
    'likes': NotRequired[str],
    'owners': NotRequired[list[ModelLetterboxdListOwner]],
    'preview_films': NotRequired[list[ModelLetterboxdFilmRef]],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLetterboxdListOwner = TypedDict('ModelLetterboxdListOwner', {
    'avatar_url': NotRequired[str],
    'display_name': NotRequired[str],
    'url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelLetterboxdMemberFollowingResponseDoc = TypedDict('ModelLetterboxdMemberFollowingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdMemberFollowersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdMemberFollowersResponse = TypedDict('ModelLetterboxdMemberFollowersResponse', {
    'display_name': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'members': NotRequired[list[ModelLetterboxdMemberPerson]],
    'page': NotRequired[int],
    'relation': NotRequired[str],
    'source_url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelLetterboxdMemberPerson = TypedDict('ModelLetterboxdMemberPerson', {
    'avatar_url': NotRequired[str],
    'display_name': NotRequired[str],
    'films_liked': NotRequired[int],
    'films_watched': NotRequired[int],
    'followers': NotRequired[int],
    'following': NotRequired[int],
    'lists': NotRequired[int],
    'uri': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelLetterboxdMemberFollowersResponseDoc = TypedDict('ModelLetterboxdMemberFollowersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdMemberFollowersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdMemberFilmsResponseDoc = TypedDict('ModelLetterboxdMemberFilmsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdMemberFilmsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdMemberFilmsResponse = TypedDict('ModelLetterboxdMemberFilmsResponse', {
    'decade': NotRequired[str],
    'display_name': NotRequired[str],
    'films': NotRequired[list[ModelLetterboxdMemberFilm]],
    'genre': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'page': NotRequired[int],
    'rating': NotRequired[str],
    'service': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'username': NotRequired[str],
    'view': NotRequired[str],
}, total=False)

ModelLetterboxdMemberFilm = TypedDict('ModelLetterboxdMemberFilm', {
    'film_id': NotRequired[int],
    'liked': NotRequired[bool],
    'rating': NotRequired[float],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'uri': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelLetterboxdMemberFilmActivityResponseDoc = TypedDict('ModelLetterboxdMemberFilmActivityResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdMemberFilmActivityResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdMemberFilmActivityResponse = TypedDict('ModelLetterboxdMemberFilmActivityResponse', {
    'entries': NotRequired[list[ModelLetterboxdMemberFilmActivityEntry]],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelLetterboxdMemberFilmActivityEntry = TypedDict('ModelLetterboxdMemberFilmActivityEntry', {
    'action': NotRequired[str],
    'logged_at': NotRequired[str],
    'rating': NotRequired[float],
    'review_author': NotRequired[str],
    'review_rating': NotRequired[float],
    'summary': NotRequired[str],
    'target_url': NotRequired[str],
    'watched_on': NotRequired[str],
}, total=False)

ModelLetterboxdMemberDiaryResponseDoc = TypedDict('ModelLetterboxdMemberDiaryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdMemberDiaryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdMemberDiaryResponse = TypedDict('ModelLetterboxdMemberDiaryResponse', {
    'display_name': NotRequired[str],
    'entries': NotRequired[list[ModelLetterboxdDiaryEntry]],
    'has_next_page': NotRequired[bool],
    'month': NotRequired[int],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
    'username': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelLetterboxdDiaryEntry = TypedDict('ModelLetterboxdDiaryEntry', {
    'date': NotRequired[str],
    'entry_uri': NotRequired[str],
    'film_id': NotRequired[int],
    'has_review': NotRequired[bool],
    'liked': NotRequired[bool],
    'rating': NotRequired[float],
    'release_year': NotRequired[int],
    'review_uri': NotRequired[str],
    'rewatch': NotRequired[bool],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'uri': NotRequired[str],
    'viewing_id': NotRequired[int],
    'viewing_number': NotRequired[int],
}, total=False)

ModelLetterboxdMemberResponseDoc = TypedDict('ModelLetterboxdMemberResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdMemberResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdMemberResponse = TypedDict('ModelLetterboxdMemberResponse', {
    'display_name': NotRequired[str],
    'films_this_year': NotRequired[int],
    'films_watched': NotRequired[int],
    'followers': NotRequired[int],
    'following': NotRequired[int],
    'lists': NotRequired[int],
    'source_url': NotRequired[str],
    'uri': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelLetterboxdListsResponseDoc = TypedDict('ModelLetterboxdListsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdListsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdListsResponse = TypedDict('ModelLetterboxdListsResponse', {
    'has_next_page': NotRequired[bool],
    'lists': NotRequired[list[ModelLetterboxdListSummary]],
    'page': NotRequired[int],
    'period': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelLetterboxdListResponseDoc = TypedDict('ModelLetterboxdListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdListResponse = TypedDict('ModelLetterboxdListResponse', {
    'clones': NotRequired[int],
    'description': NotRequired[str],
    'description_html': NotRequired[str],
    'entries': NotRequired[list[ModelLetterboxdListEntry]],
    'film_count': NotRequired[int],
    'has_next_page': NotRequired[bool],
    'id': NotRequired[int],
    'likes': NotRequired[int],
    'owners': NotRequired[list[ModelLetterboxdListOwner]],
    'page': NotRequired[int],
    'page_count': NotRequired[int],
    'published_at': NotRequired[str],
    'ranked': NotRequired[bool],
    'short_url': NotRequired[str],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
    'tags': NotRequired[list[ModelLetterboxdListTag]],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLetterboxdListTag = TypedDict('ModelLetterboxdListTag', {
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLetterboxdListEntry = TypedDict('ModelLetterboxdListEntry', {
    'entry_id': NotRequired[int],
    'owner_rating': NotRequired[float],
    'position': NotRequired[int],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'uri': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelLetterboxdFilmsFiltersResponseDoc = TypedDict('ModelLetterboxdFilmsFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdFilmsFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdFilmsFiltersResponse = TypedDict('ModelLetterboxdFilmsFiltersResponse', {
    'countries': NotRequired[list[ModelLetterboxdCountryValue]],
    'decades': NotRequired[list[ModelLetterboxdFilterValue]],
    'genres': NotRequired[list[ModelLetterboxdFilterValue]],
    'language_note': NotRequired[str],
    'periods': NotRequired[list[str]],
    'services': NotRequired[list[ModelLetterboxdFilterValue]],
    'sorts': NotRequired[list[ModelLetterboxdFilterValue]],
    'upcoming': NotRequired[bool],
    'year_max': NotRequired[int],
    'year_min': NotRequired[int],
}, total=False)

ModelLetterboxdFilterValue = TypedDict('ModelLetterboxdFilterValue', {
    'label': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelLetterboxdCountryValue = TypedDict('ModelLetterboxdCountryValue', {
    'code': NotRequired[str],
    'films': NotRequired[int],
    'label': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelLetterboxdFilmsResponseDoc = TypedDict('ModelLetterboxdFilmsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdFilmsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdFilmsResponse = TypedDict('ModelLetterboxdFilmsResponse', {
    'country': NotRequired[str],
    'decade': NotRequired[str],
    'films': NotRequired[list[ModelLetterboxdBrowseFilm]],
    'genre': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'heading': NotRequired[str],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'period': NotRequired[str],
    'service': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'upcoming': NotRequired[bool],
    'year': NotRequired[str],
}, total=False)

ModelLetterboxdBrowseFilm = TypedDict('ModelLetterboxdBrowseFilm', {
    'average_rating': NotRequired[float],
    'film_id': NotRequired[int],
    'lid': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'uri': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelLetterboxdSimilarResponseDoc = TypedDict('ModelLetterboxdSimilarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdSimilarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdSimilarResponse = TypedDict('ModelLetterboxdSimilarResponse', {
    'films': NotRequired[list[ModelLetterboxdFilmRef]],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelLetterboxdReviewsResponseDoc = TypedDict('ModelLetterboxdReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdReviewsResponse = TypedDict('ModelLetterboxdReviewsResponse', {
    'has_next_page': NotRequired[bool],
    'page': NotRequired[int],
    'rating': NotRequired[str],
    'reviews': NotRequired[list[ModelLetterboxdReview]],
    'slug': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelLetterboxdReview = TypedDict('ModelLetterboxdReview', {
    'comment_count': NotRequired[int],
    'contains_spoilers': NotRequired[bool],
    'date': NotRequired[str],
    'display_name': NotRequired[str],
    'like_count': NotRequired[int],
    'liked': NotRequired[bool],
    'rating': NotRequired[float],
    'text': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelLetterboxdRatingHistogramResponseDoc = TypedDict('ModelLetterboxdRatingHistogramResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdRatingHistogramResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdRatingHistogramResponse = TypedDict('ModelLetterboxdRatingHistogramResponse', {
    'buckets': NotRequired[list[ModelLetterboxdRatingBucket]],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
    'total_ratings': NotRequired[int],
}, total=False)

ModelLetterboxdRatingBucket = TypedDict('ModelLetterboxdRatingBucket', {
    'count': NotRequired[int],
    'percent': NotRequired[int],
    'stars': NotRequired[float],
}, total=False)

ModelLetterboxdFilmMembersResponseDoc = TypedDict('ModelLetterboxdFilmMembersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdFilmMembersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdFilmMembersResponse = TypedDict('ModelLetterboxdFilmMembersResponse', {
    'counts': NotRequired[ModelLetterboxdFilmMemberCounts],
    'has_next_page': NotRequired[bool],
    'members': NotRequired[list[ModelLetterboxdFilmMember]],
    'page': NotRequired[int],
    'rating': NotRequired[str],
    'slug': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelLetterboxdFilmMember = TypedDict('ModelLetterboxdFilmMember', {
    'activity_url': NotRequired[str],
    'avatar_url': NotRequired[str],
    'display_name': NotRequired[str],
    'liked': NotRequired[bool],
    'rating': NotRequired[float],
    'review_url': NotRequired[str],
    'url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelLetterboxdFilmMemberCounts = TypedDict('ModelLetterboxdFilmMemberCounts', {
    'fans': NotRequired[int],
    'likes': NotRequired[int],
    'lists': NotRequired[int],
    'members': NotRequired[int],
    'reviews': NotRequired[int],
}, total=False)

ModelLetterboxdFilmResponseDoc = TypedDict('ModelLetterboxdFilmResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLetterboxdFilmResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLetterboxdFilmResponse = TypedDict('ModelLetterboxdFilmResponse', {
    'alternative_titles': NotRequired[list[str]],
    'cast': NotRequired[list[ModelLetterboxdPersonCredit]],
    'cast_credits': NotRequired[list[ModelLetterboxdCastCredit]],
    'countries': NotRequired[list[str]],
    'crew': NotRequired[list[ModelLetterboxdCrewGroup]],
    'directors': NotRequired[list[ModelLetterboxdPersonCredit]],
    'external_links': NotRequired[list[ModelLetterboxdExternalLink]],
    'genres': NotRequired[list[str]],
    'languages': NotRequired[list[str]],
    'poster_url': NotRequired[str],
    'primary_language': NotRequired[str],
    'production_companies': NotRequired[list[str]],
    'rating': NotRequired[ModelLetterboxdFilmRating],
    'release_date': NotRequired[str],
    'releases': NotRequired[list[ModelLetterboxdReleaseGroup]],
    'runtime_minutes': NotRequired[int],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
    'spoken_languages': NotRequired[list[str]],
    'studios': NotRequired[list[ModelLetterboxdNamedLink]],
    'synopsis': NotRequired[str],
    'themes': NotRequired[list[ModelLetterboxdNamedLink]],
    'title': NotRequired[str],
    'uri': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelLetterboxdNamedLink = TypedDict('ModelLetterboxdNamedLink', {
    'name': NotRequired[str],
    'path': NotRequired[str],
}, total=False)

ModelLetterboxdReleaseGroup = TypedDict('ModelLetterboxdReleaseGroup', {
    'releases': NotRequired[list[ModelLetterboxdFilmRelease]],
    'type': NotRequired[str],
}, total=False)

ModelLetterboxdFilmRelease = TypedDict('ModelLetterboxdFilmRelease', {
    'certification': NotRequired[str],
    'country': NotRequired[str],
    'date': NotRequired[str],
    'note': NotRequired[str],
}, total=False)

ModelLetterboxdFilmRating = TypedDict('ModelLetterboxdFilmRating', {
    'average': NotRequired[float],
    'count': NotRequired[int],
    'review_count': NotRequired[int],
}, total=False)

ModelLetterboxdExternalLink = TypedDict('ModelLetterboxdExternalLink', {
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLetterboxdPersonCredit = TypedDict('ModelLetterboxdPersonCredit', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelLetterboxdCrewGroup = TypedDict('ModelLetterboxdCrewGroup', {
    'people': NotRequired[list[ModelLetterboxdPersonCredit]],
    'role': NotRequired[str],
    'role_slug': NotRequired[str],
}, total=False)

ModelLetterboxdCastCredit = TypedDict('ModelLetterboxdCastCredit', {
    'character': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

LetterboxdFilmResponse = ModelLetterboxdFilmResponseDoc
LetterboxdFilmParams = TypedDict('LetterboxdFilmParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

LetterboxdFilmMembersResponse = ModelLetterboxdFilmMembersResponseDoc
LetterboxdFilmMembersParams = TypedDict('LetterboxdFilmMembersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'type': NotRequired[Literal['members', 'fans', 'likes']],
    'sort': NotRequired[Literal['date', 'date-earliest', 'name', 'popular']],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdFilmRatingHistogramResponse = ModelLetterboxdRatingHistogramResponseDoc
LetterboxdFilmRatingHistogramParams = TypedDict('LetterboxdFilmRatingHistogramParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

LetterboxdFilmReviewsResponse = ModelLetterboxdReviewsResponseDoc
LetterboxdFilmReviewsParams = TypedDict('LetterboxdFilmReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['activity', 'added', 'added-earliest', 'entry-rating', 'entry-rating-lowest']],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdFilmSimilarResponse = ModelLetterboxdSimilarResponseDoc
LetterboxdFilmSimilarParams = TypedDict('LetterboxdFilmSimilarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'limit': NotRequired[int],
}, total=False)

LetterboxdFilmsResponse = ModelLetterboxdFilmsResponseDoc
LetterboxdFilmsParams = TypedDict('LetterboxdFilmsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort': NotRequired[Literal['popular', 'name', 'release', 'release-earliest', 'rating', 'rating-lowest', 'shortest', 'longest']],
    'period': NotRequired[Literal['day', 'week', 'month', 'year']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'year': NotRequired[str],
    'upcoming': NotRequired[bool],
    'service': NotRequired[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

LetterboxdFilmsFiltersResponse = ModelLetterboxdFilmsFiltersResponseDoc
LetterboxdFilmsFiltersParams = TypedDict('LetterboxdFilmsFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LetterboxdListResponse = ModelLetterboxdListResponseDoc
LetterboxdListParams = TypedDict('LetterboxdListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdListsResponse = ModelLetterboxdListsResponseDoc
LetterboxdListsParams = TypedDict('LetterboxdListsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'period': NotRequired[Literal['week', 'month', 'year']],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberResponse = ModelLetterboxdMemberResponseDoc
LetterboxdMemberParams = TypedDict('LetterboxdMemberParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

LetterboxdMemberDiaryResponse = ModelLetterboxdMemberDiaryResponseDoc
LetterboxdMemberDiaryParams = TypedDict('LetterboxdMemberDiaryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFilmActivityResponse = ModelLetterboxdMemberFilmActivityResponseDoc
LetterboxdMemberFilmActivityParams = TypedDict('LetterboxdMemberFilmActivityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

LetterboxdMemberFilmsResponse = ModelLetterboxdMemberFilmsResponseDoc
LetterboxdMemberFilmsParams = TypedDict('LetterboxdMemberFilmsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'view': NotRequired[Literal['films', 'likes']],
    'sort': NotRequired[Literal['release', 'date', 'date-earliest', 'entry-rating', 'entry-rating-lowest', 'longest', 'name', 'popular', 'rated-date', 'rated-date-earliest', 'rating', 'rating-lowest', 'release-earliest', 'shortest', 'shuffle']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'service': NotRequired[str],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFollowersResponse = ModelLetterboxdMemberFollowersResponseDoc
LetterboxdMemberFollowersParams = TypedDict('LetterboxdMemberFollowersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFollowingResponse = ModelLetterboxdMemberFollowingResponseDoc
LetterboxdMemberFollowingParams = TypedDict('LetterboxdMemberFollowingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberListsResponse = ModelLetterboxdMemberListsResponseDoc
LetterboxdMemberListsParams = TypedDict('LetterboxdMemberListsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberWatchlistResponse = ModelLetterboxdMemberWatchlistResponseDoc
LetterboxdMemberWatchlistParams = TypedDict('LetterboxdMemberWatchlistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'sort': NotRequired[Literal['added', 'added-earliest', 'name', 'popular', 'shuffle', 'release', 'release-earliest', 'rating', 'rating-lowest', 'shortest', 'longest', 'owner-diary', 'owner-diary-earliest', 'owner-rating', 'owner-rating-lowest']],
    'page': NotRequired[int],
}, total=False)

LetterboxdOptionsResponse = ModelLetterboxdOptionsResponseDoc
LetterboxdOptionsParams = TypedDict('LetterboxdOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LetterboxdPersonResponse = ModelLetterboxdPersonResponseDoc
LetterboxdPersonParams = TypedDict('LetterboxdPersonParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'role': NotRequired[Literal['actor', 'director', 'writer', 'producer', 'executive-producer', 'editor', 'cinematography', 'composer', 'production-design', 'art-direction', 'costume-design', 'makeup', 'sound', 'visual-effects', 'special-effects', 'stunts', 'lighting', 'set-decoration', 'additional-directing', 'additional-photography', 'assistant-director', 'camera-operator', 'story', 'songs']],
    'limit': NotRequired[int],
}, total=False)

LetterboxdPopularResponse = ModelLetterboxdPopularResponseDoc
LetterboxdPopularParams = TypedDict('LetterboxdPopularParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'period': NotRequired[Literal['day', 'week', 'month', 'year']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LetterboxdSearchResponse = ModelLetterboxdSearchResponseDoc
LetterboxdSearchParams = TypedDict('LetterboxdSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'type': NotRequired[Literal['film']],
    'limit': NotRequired[int],
}, total=False)

class LetterboxdGroup:
    @overload
    def film(self, **params: Unpack[LetterboxdFilmStreamParams]) -> BinaryIO: ...
    @overload
    def film(self, **params: Unpack[LetterboxdFilmTextResponseParams]) -> str: ...
    @overload
    def film(self, **params: Unpack[LetterboxdFilmDefaultParams]) -> LetterboxdFilmResponse: ...
    @overload
    def film_members(self, **params: Unpack[LetterboxdFilmMembersStreamParams]) -> BinaryIO: ...
    @overload
    def film_members(self, **params: Unpack[LetterboxdFilmMembersTextResponseParams]) -> str: ...
    @overload
    def film_members(self, **params: Unpack[LetterboxdFilmMembersDefaultParams]) -> LetterboxdFilmMembersResponse: ...
    @overload
    def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramStreamParams]) -> BinaryIO: ...
    @overload
    def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramTextResponseParams]) -> str: ...
    @overload
    def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramDefaultParams]) -> LetterboxdFilmRatingHistogramResponse: ...
    @overload
    def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsTextResponseParams]) -> str: ...
    @overload
    def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsDefaultParams]) -> LetterboxdFilmReviewsResponse: ...
    @overload
    def film_similar(self, **params: Unpack[LetterboxdFilmSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def film_similar(self, **params: Unpack[LetterboxdFilmSimilarTextResponseParams]) -> str: ...
    @overload
    def film_similar(self, **params: Unpack[LetterboxdFilmSimilarDefaultParams]) -> LetterboxdFilmSimilarResponse: ...
    @overload
    def films(self, **params: Unpack[LetterboxdFilmsStreamParams]) -> BinaryIO: ...
    @overload
    def films(self, **params: Unpack[LetterboxdFilmsTextResponseParams]) -> str: ...
    @overload
    def films(self, **params: Unpack[LetterboxdFilmsDefaultParams]) -> LetterboxdFilmsResponse: ...
    @overload
    def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersTextResponseParams]) -> str: ...
    @overload
    def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersDefaultParams]) -> LetterboxdFilmsFiltersResponse: ...
    @overload
    def list(self, **params: Unpack[LetterboxdListStreamParams]) -> BinaryIO: ...
    @overload
    def list(self, **params: Unpack[LetterboxdListTextResponseParams]) -> str: ...
    @overload
    def list(self, **params: Unpack[LetterboxdListDefaultParams]) -> LetterboxdListResponse: ...
    @overload
    def lists(self, **params: Unpack[LetterboxdListsStreamParams]) -> BinaryIO: ...
    @overload
    def lists(self, **params: Unpack[LetterboxdListsTextResponseParams]) -> str: ...
    @overload
    def lists(self, **params: Unpack[LetterboxdListsDefaultParams]) -> LetterboxdListsResponse: ...
    @overload
    def member(self, **params: Unpack[LetterboxdMemberStreamParams]) -> BinaryIO: ...
    @overload
    def member(self, **params: Unpack[LetterboxdMemberTextResponseParams]) -> str: ...
    @overload
    def member(self, **params: Unpack[LetterboxdMemberDefaultParams]) -> LetterboxdMemberResponse: ...
    @overload
    def member_diary(self, **params: Unpack[LetterboxdMemberDiaryStreamParams]) -> BinaryIO: ...
    @overload
    def member_diary(self, **params: Unpack[LetterboxdMemberDiaryTextResponseParams]) -> str: ...
    @overload
    def member_diary(self, **params: Unpack[LetterboxdMemberDiaryDefaultParams]) -> LetterboxdMemberDiaryResponse: ...
    @overload
    def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityStreamParams]) -> BinaryIO: ...
    @overload
    def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityTextResponseParams]) -> str: ...
    @overload
    def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityDefaultParams]) -> LetterboxdMemberFilmActivityResponse: ...
    @overload
    def member_films(self, **params: Unpack[LetterboxdMemberFilmsStreamParams]) -> BinaryIO: ...
    @overload
    def member_films(self, **params: Unpack[LetterboxdMemberFilmsTextResponseParams]) -> str: ...
    @overload
    def member_films(self, **params: Unpack[LetterboxdMemberFilmsDefaultParams]) -> LetterboxdMemberFilmsResponse: ...
    @overload
    def member_followers(self, **params: Unpack[LetterboxdMemberFollowersStreamParams]) -> BinaryIO: ...
    @overload
    def member_followers(self, **params: Unpack[LetterboxdMemberFollowersTextResponseParams]) -> str: ...
    @overload
    def member_followers(self, **params: Unpack[LetterboxdMemberFollowersDefaultParams]) -> LetterboxdMemberFollowersResponse: ...
    @overload
    def member_following(self, **params: Unpack[LetterboxdMemberFollowingStreamParams]) -> BinaryIO: ...
    @overload
    def member_following(self, **params: Unpack[LetterboxdMemberFollowingTextResponseParams]) -> str: ...
    @overload
    def member_following(self, **params: Unpack[LetterboxdMemberFollowingDefaultParams]) -> LetterboxdMemberFollowingResponse: ...
    @overload
    def member_lists(self, **params: Unpack[LetterboxdMemberListsStreamParams]) -> BinaryIO: ...
    @overload
    def member_lists(self, **params: Unpack[LetterboxdMemberListsTextResponseParams]) -> str: ...
    @overload
    def member_lists(self, **params: Unpack[LetterboxdMemberListsDefaultParams]) -> LetterboxdMemberListsResponse: ...
    @overload
    def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistStreamParams]) -> BinaryIO: ...
    @overload
    def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistTextResponseParams]) -> str: ...
    @overload
    def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistDefaultParams]) -> LetterboxdMemberWatchlistResponse: ...
    @overload
    def options(self, **params: Unpack[LetterboxdOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def options(self, **params: Unpack[LetterboxdOptionsTextResponseParams]) -> str: ...
    @overload
    def options(self, **params: Unpack[LetterboxdOptionsDefaultParams]) -> LetterboxdOptionsResponse: ...
    @overload
    def person(self, **params: Unpack[LetterboxdPersonStreamParams]) -> BinaryIO: ...
    @overload
    def person(self, **params: Unpack[LetterboxdPersonTextResponseParams]) -> str: ...
    @overload
    def person(self, **params: Unpack[LetterboxdPersonDefaultParams]) -> LetterboxdPersonResponse: ...
    @overload
    def popular(self, **params: Unpack[LetterboxdPopularStreamParams]) -> BinaryIO: ...
    @overload
    def popular(self, **params: Unpack[LetterboxdPopularTextResponseParams]) -> str: ...
    @overload
    def popular(self, **params: Unpack[LetterboxdPopularDefaultParams]) -> LetterboxdPopularResponse: ...
    @overload
    def search(self, **params: Unpack[LetterboxdSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[LetterboxdSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[LetterboxdSearchDefaultParams]) -> LetterboxdSearchResponse: ...

OperationId = Literal[
    'letterboxd-film',
    'letterboxd-film-members',
    'letterboxd-film-rating-histogram',
    'letterboxd-film-reviews',
    'letterboxd-film-similar',
    'letterboxd-films',
    'letterboxd-films-filters',
    'letterboxd-list',
    'letterboxd-lists',
    'letterboxd-member',
    'letterboxd-member-diary',
    'letterboxd-member-film-activity',
    'letterboxd-member-films',
    'letterboxd-member-followers',
    'letterboxd-member-following',
    'letterboxd-member-lists',
    'letterboxd-member-watchlist',
    'letterboxd-options',
    'letterboxd-person',
    'letterboxd-popular',
    'letterboxd-search',
]

class CrawloraClient:
    letterboxd: LetterboxdGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-film'],
        params: LetterboxdFilmParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-film-members'],
        params: LetterboxdFilmMembersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmMembersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-film-rating-histogram'],
        params: LetterboxdFilmRatingHistogramParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmRatingHistogramResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-film-reviews'],
        params: LetterboxdFilmReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-film-similar'],
        params: LetterboxdFilmSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmSimilarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-films'],
        params: LetterboxdFilmsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-films-filters'],
        params: LetterboxdFilmsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmsFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-list'],
        params: LetterboxdListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-lists'],
        params: LetterboxdListsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdListsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-member'],
        params: LetterboxdMemberParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-member-diary'],
        params: LetterboxdMemberDiaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberDiaryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-member-film-activity'],
        params: LetterboxdMemberFilmActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberFilmActivityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-member-films'],
        params: LetterboxdMemberFilmsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberFilmsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-member-followers'],
        params: LetterboxdMemberFollowersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberFollowersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-member-following'],
        params: LetterboxdMemberFollowingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberFollowingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-member-lists'],
        params: LetterboxdMemberListsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberListsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-member-watchlist'],
        params: LetterboxdMemberWatchlistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberWatchlistResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-options'],
        params: LetterboxdOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-person'],
        params: LetterboxdPersonParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdPersonResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-popular'],
        params: LetterboxdPopularParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdPopularResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['letterboxd-search'],
        params: LetterboxdSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-film'],
        params: LetterboxdFilmParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-film-members'],
        params: LetterboxdFilmMembersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmMembersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-film-rating-histogram'],
        params: LetterboxdFilmRatingHistogramParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmRatingHistogramResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-film-reviews'],
        params: LetterboxdFilmReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-film-similar'],
        params: LetterboxdFilmSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmSimilarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-films'],
        params: LetterboxdFilmsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-films-filters'],
        params: LetterboxdFilmsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdFilmsFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-list'],
        params: LetterboxdListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-lists'],
        params: LetterboxdListsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdListsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-member'],
        params: LetterboxdMemberParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-member-diary'],
        params: LetterboxdMemberDiaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberDiaryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-member-film-activity'],
        params: LetterboxdMemberFilmActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberFilmActivityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-member-films'],
        params: LetterboxdMemberFilmsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberFilmsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-member-followers'],
        params: LetterboxdMemberFollowersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberFollowersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-member-following'],
        params: LetterboxdMemberFollowingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberFollowingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-member-lists'],
        params: LetterboxdMemberListsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberListsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-member-watchlist'],
        params: LetterboxdMemberWatchlistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdMemberWatchlistResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-options'],
        params: LetterboxdOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-person'],
        params: LetterboxdPersonParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdPersonResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-popular'],
        params: LetterboxdPopularParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdPopularResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['letterboxd-search'],
        params: LetterboxdSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LetterboxdSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class LetterboxdClient(CrawloraClient):
    def __enter__(self) -> LetterboxdClient: ...
    @overload
    def film(self, **params: Unpack[LetterboxdFilmStreamParams]) -> BinaryIO: ...
    @overload
    def film(self, **params: Unpack[LetterboxdFilmTextResponseParams]) -> str: ...
    @overload
    def film(self, **params: Unpack[LetterboxdFilmDefaultParams]) -> LetterboxdFilmResponse: ...
    @overload
    def film_members(self, **params: Unpack[LetterboxdFilmMembersStreamParams]) -> BinaryIO: ...
    @overload
    def film_members(self, **params: Unpack[LetterboxdFilmMembersTextResponseParams]) -> str: ...
    @overload
    def film_members(self, **params: Unpack[LetterboxdFilmMembersDefaultParams]) -> LetterboxdFilmMembersResponse: ...
    @overload
    def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramStreamParams]) -> BinaryIO: ...
    @overload
    def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramTextResponseParams]) -> str: ...
    @overload
    def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramDefaultParams]) -> LetterboxdFilmRatingHistogramResponse: ...
    @overload
    def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsTextResponseParams]) -> str: ...
    @overload
    def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsDefaultParams]) -> LetterboxdFilmReviewsResponse: ...
    @overload
    def film_similar(self, **params: Unpack[LetterboxdFilmSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def film_similar(self, **params: Unpack[LetterboxdFilmSimilarTextResponseParams]) -> str: ...
    @overload
    def film_similar(self, **params: Unpack[LetterboxdFilmSimilarDefaultParams]) -> LetterboxdFilmSimilarResponse: ...
    @overload
    def films(self, **params: Unpack[LetterboxdFilmsStreamParams]) -> BinaryIO: ...
    @overload
    def films(self, **params: Unpack[LetterboxdFilmsTextResponseParams]) -> str: ...
    @overload
    def films(self, **params: Unpack[LetterboxdFilmsDefaultParams]) -> LetterboxdFilmsResponse: ...
    @overload
    def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersTextResponseParams]) -> str: ...
    @overload
    def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersDefaultParams]) -> LetterboxdFilmsFiltersResponse: ...
    @overload
    def list(self, **params: Unpack[LetterboxdListStreamParams]) -> BinaryIO: ...
    @overload
    def list(self, **params: Unpack[LetterboxdListTextResponseParams]) -> str: ...
    @overload
    def list(self, **params: Unpack[LetterboxdListDefaultParams]) -> LetterboxdListResponse: ...
    @overload
    def lists(self, **params: Unpack[LetterboxdListsStreamParams]) -> BinaryIO: ...
    @overload
    def lists(self, **params: Unpack[LetterboxdListsTextResponseParams]) -> str: ...
    @overload
    def lists(self, **params: Unpack[LetterboxdListsDefaultParams]) -> LetterboxdListsResponse: ...
    @overload
    def member(self, **params: Unpack[LetterboxdMemberStreamParams]) -> BinaryIO: ...
    @overload
    def member(self, **params: Unpack[LetterboxdMemberTextResponseParams]) -> str: ...
    @overload
    def member(self, **params: Unpack[LetterboxdMemberDefaultParams]) -> LetterboxdMemberResponse: ...
    @overload
    def member_diary(self, **params: Unpack[LetterboxdMemberDiaryStreamParams]) -> BinaryIO: ...
    @overload
    def member_diary(self, **params: Unpack[LetterboxdMemberDiaryTextResponseParams]) -> str: ...
    @overload
    def member_diary(self, **params: Unpack[LetterboxdMemberDiaryDefaultParams]) -> LetterboxdMemberDiaryResponse: ...
    @overload
    def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityStreamParams]) -> BinaryIO: ...
    @overload
    def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityTextResponseParams]) -> str: ...
    @overload
    def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityDefaultParams]) -> LetterboxdMemberFilmActivityResponse: ...
    @overload
    def member_films(self, **params: Unpack[LetterboxdMemberFilmsStreamParams]) -> BinaryIO: ...
    @overload
    def member_films(self, **params: Unpack[LetterboxdMemberFilmsTextResponseParams]) -> str: ...
    @overload
    def member_films(self, **params: Unpack[LetterboxdMemberFilmsDefaultParams]) -> LetterboxdMemberFilmsResponse: ...
    @overload
    def member_followers(self, **params: Unpack[LetterboxdMemberFollowersStreamParams]) -> BinaryIO: ...
    @overload
    def member_followers(self, **params: Unpack[LetterboxdMemberFollowersTextResponseParams]) -> str: ...
    @overload
    def member_followers(self, **params: Unpack[LetterboxdMemberFollowersDefaultParams]) -> LetterboxdMemberFollowersResponse: ...
    @overload
    def member_following(self, **params: Unpack[LetterboxdMemberFollowingStreamParams]) -> BinaryIO: ...
    @overload
    def member_following(self, **params: Unpack[LetterboxdMemberFollowingTextResponseParams]) -> str: ...
    @overload
    def member_following(self, **params: Unpack[LetterboxdMemberFollowingDefaultParams]) -> LetterboxdMemberFollowingResponse: ...
    @overload
    def member_lists(self, **params: Unpack[LetterboxdMemberListsStreamParams]) -> BinaryIO: ...
    @overload
    def member_lists(self, **params: Unpack[LetterboxdMemberListsTextResponseParams]) -> str: ...
    @overload
    def member_lists(self, **params: Unpack[LetterboxdMemberListsDefaultParams]) -> LetterboxdMemberListsResponse: ...
    @overload
    def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistStreamParams]) -> BinaryIO: ...
    @overload
    def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistTextResponseParams]) -> str: ...
    @overload
    def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistDefaultParams]) -> LetterboxdMemberWatchlistResponse: ...
    @overload
    def options(self, **params: Unpack[LetterboxdOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def options(self, **params: Unpack[LetterboxdOptionsTextResponseParams]) -> str: ...
    @overload
    def options(self, **params: Unpack[LetterboxdOptionsDefaultParams]) -> LetterboxdOptionsResponse: ...
    @overload
    def person(self, **params: Unpack[LetterboxdPersonStreamParams]) -> BinaryIO: ...
    @overload
    def person(self, **params: Unpack[LetterboxdPersonTextResponseParams]) -> str: ...
    @overload
    def person(self, **params: Unpack[LetterboxdPersonDefaultParams]) -> LetterboxdPersonResponse: ...
    @overload
    def popular(self, **params: Unpack[LetterboxdPopularStreamParams]) -> BinaryIO: ...
    @overload
    def popular(self, **params: Unpack[LetterboxdPopularTextResponseParams]) -> str: ...
    @overload
    def popular(self, **params: Unpack[LetterboxdPopularDefaultParams]) -> LetterboxdPopularResponse: ...
    @overload
    def search(self, **params: Unpack[LetterboxdSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[LetterboxdSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[LetterboxdSearchDefaultParams]) -> LetterboxdSearchResponse: ...

class AsyncLetterboxdClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncLetterboxdClient: ...
    letterboxd: _AsyncLetterboxdGroup
    @overload
    async def film(self, **params: Unpack[LetterboxdFilmStreamParams]) -> BinaryIO: ...
    @overload
    async def film(self, **params: Unpack[LetterboxdFilmTextResponseParams]) -> str: ...
    @overload
    async def film(self, **params: Unpack[LetterboxdFilmDefaultParams]) -> LetterboxdFilmResponse: ...
    @overload
    async def film_members(self, **params: Unpack[LetterboxdFilmMembersStreamParams]) -> BinaryIO: ...
    @overload
    async def film_members(self, **params: Unpack[LetterboxdFilmMembersTextResponseParams]) -> str: ...
    @overload
    async def film_members(self, **params: Unpack[LetterboxdFilmMembersDefaultParams]) -> LetterboxdFilmMembersResponse: ...
    @overload
    async def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramStreamParams]) -> BinaryIO: ...
    @overload
    async def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramTextResponseParams]) -> str: ...
    @overload
    async def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramDefaultParams]) -> LetterboxdFilmRatingHistogramResponse: ...
    @overload
    async def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsTextResponseParams]) -> str: ...
    @overload
    async def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsDefaultParams]) -> LetterboxdFilmReviewsResponse: ...
    @overload
    async def film_similar(self, **params: Unpack[LetterboxdFilmSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def film_similar(self, **params: Unpack[LetterboxdFilmSimilarTextResponseParams]) -> str: ...
    @overload
    async def film_similar(self, **params: Unpack[LetterboxdFilmSimilarDefaultParams]) -> LetterboxdFilmSimilarResponse: ...
    @overload
    async def films(self, **params: Unpack[LetterboxdFilmsStreamParams]) -> BinaryIO: ...
    @overload
    async def films(self, **params: Unpack[LetterboxdFilmsTextResponseParams]) -> str: ...
    @overload
    async def films(self, **params: Unpack[LetterboxdFilmsDefaultParams]) -> LetterboxdFilmsResponse: ...
    @overload
    async def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersTextResponseParams]) -> str: ...
    @overload
    async def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersDefaultParams]) -> LetterboxdFilmsFiltersResponse: ...
    @overload
    async def list(self, **params: Unpack[LetterboxdListStreamParams]) -> BinaryIO: ...
    @overload
    async def list(self, **params: Unpack[LetterboxdListTextResponseParams]) -> str: ...
    @overload
    async def list(self, **params: Unpack[LetterboxdListDefaultParams]) -> LetterboxdListResponse: ...
    @overload
    async def lists(self, **params: Unpack[LetterboxdListsStreamParams]) -> BinaryIO: ...
    @overload
    async def lists(self, **params: Unpack[LetterboxdListsTextResponseParams]) -> str: ...
    @overload
    async def lists(self, **params: Unpack[LetterboxdListsDefaultParams]) -> LetterboxdListsResponse: ...
    @overload
    async def member(self, **params: Unpack[LetterboxdMemberStreamParams]) -> BinaryIO: ...
    @overload
    async def member(self, **params: Unpack[LetterboxdMemberTextResponseParams]) -> str: ...
    @overload
    async def member(self, **params: Unpack[LetterboxdMemberDefaultParams]) -> LetterboxdMemberResponse: ...
    @overload
    async def member_diary(self, **params: Unpack[LetterboxdMemberDiaryStreamParams]) -> BinaryIO: ...
    @overload
    async def member_diary(self, **params: Unpack[LetterboxdMemberDiaryTextResponseParams]) -> str: ...
    @overload
    async def member_diary(self, **params: Unpack[LetterboxdMemberDiaryDefaultParams]) -> LetterboxdMemberDiaryResponse: ...
    @overload
    async def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityTextResponseParams]) -> str: ...
    @overload
    async def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityDefaultParams]) -> LetterboxdMemberFilmActivityResponse: ...
    @overload
    async def member_films(self, **params: Unpack[LetterboxdMemberFilmsStreamParams]) -> BinaryIO: ...
    @overload
    async def member_films(self, **params: Unpack[LetterboxdMemberFilmsTextResponseParams]) -> str: ...
    @overload
    async def member_films(self, **params: Unpack[LetterboxdMemberFilmsDefaultParams]) -> LetterboxdMemberFilmsResponse: ...
    @overload
    async def member_followers(self, **params: Unpack[LetterboxdMemberFollowersStreamParams]) -> BinaryIO: ...
    @overload
    async def member_followers(self, **params: Unpack[LetterboxdMemberFollowersTextResponseParams]) -> str: ...
    @overload
    async def member_followers(self, **params: Unpack[LetterboxdMemberFollowersDefaultParams]) -> LetterboxdMemberFollowersResponse: ...
    @overload
    async def member_following(self, **params: Unpack[LetterboxdMemberFollowingStreamParams]) -> BinaryIO: ...
    @overload
    async def member_following(self, **params: Unpack[LetterboxdMemberFollowingTextResponseParams]) -> str: ...
    @overload
    async def member_following(self, **params: Unpack[LetterboxdMemberFollowingDefaultParams]) -> LetterboxdMemberFollowingResponse: ...
    @overload
    async def member_lists(self, **params: Unpack[LetterboxdMemberListsStreamParams]) -> BinaryIO: ...
    @overload
    async def member_lists(self, **params: Unpack[LetterboxdMemberListsTextResponseParams]) -> str: ...
    @overload
    async def member_lists(self, **params: Unpack[LetterboxdMemberListsDefaultParams]) -> LetterboxdMemberListsResponse: ...
    @overload
    async def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistStreamParams]) -> BinaryIO: ...
    @overload
    async def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistTextResponseParams]) -> str: ...
    @overload
    async def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistDefaultParams]) -> LetterboxdMemberWatchlistResponse: ...
    @overload
    async def options(self, **params: Unpack[LetterboxdOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def options(self, **params: Unpack[LetterboxdOptionsTextResponseParams]) -> str: ...
    @overload
    async def options(self, **params: Unpack[LetterboxdOptionsDefaultParams]) -> LetterboxdOptionsResponse: ...
    @overload
    async def person(self, **params: Unpack[LetterboxdPersonStreamParams]) -> BinaryIO: ...
    @overload
    async def person(self, **params: Unpack[LetterboxdPersonTextResponseParams]) -> str: ...
    @overload
    async def person(self, **params: Unpack[LetterboxdPersonDefaultParams]) -> LetterboxdPersonResponse: ...
    @overload
    async def popular(self, **params: Unpack[LetterboxdPopularStreamParams]) -> BinaryIO: ...
    @overload
    async def popular(self, **params: Unpack[LetterboxdPopularTextResponseParams]) -> str: ...
    @overload
    async def popular(self, **params: Unpack[LetterboxdPopularDefaultParams]) -> LetterboxdPopularResponse: ...
    @overload
    async def search(self, **params: Unpack[LetterboxdSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[LetterboxdSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[LetterboxdSearchDefaultParams]) -> LetterboxdSearchResponse: ...

class _AsyncLetterboxdGroup:
    @overload
    async def film(self, **params: Unpack[LetterboxdFilmStreamParams]) -> BinaryIO: ...
    @overload
    async def film(self, **params: Unpack[LetterboxdFilmTextResponseParams]) -> str: ...
    @overload
    async def film(self, **params: Unpack[LetterboxdFilmDefaultParams]) -> LetterboxdFilmResponse: ...
    @overload
    async def film_members(self, **params: Unpack[LetterboxdFilmMembersStreamParams]) -> BinaryIO: ...
    @overload
    async def film_members(self, **params: Unpack[LetterboxdFilmMembersTextResponseParams]) -> str: ...
    @overload
    async def film_members(self, **params: Unpack[LetterboxdFilmMembersDefaultParams]) -> LetterboxdFilmMembersResponse: ...
    @overload
    async def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramStreamParams]) -> BinaryIO: ...
    @overload
    async def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramTextResponseParams]) -> str: ...
    @overload
    async def film_rating_histogram(self, **params: Unpack[LetterboxdFilmRatingHistogramDefaultParams]) -> LetterboxdFilmRatingHistogramResponse: ...
    @overload
    async def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsTextResponseParams]) -> str: ...
    @overload
    async def film_reviews(self, **params: Unpack[LetterboxdFilmReviewsDefaultParams]) -> LetterboxdFilmReviewsResponse: ...
    @overload
    async def film_similar(self, **params: Unpack[LetterboxdFilmSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def film_similar(self, **params: Unpack[LetterboxdFilmSimilarTextResponseParams]) -> str: ...
    @overload
    async def film_similar(self, **params: Unpack[LetterboxdFilmSimilarDefaultParams]) -> LetterboxdFilmSimilarResponse: ...
    @overload
    async def films(self, **params: Unpack[LetterboxdFilmsStreamParams]) -> BinaryIO: ...
    @overload
    async def films(self, **params: Unpack[LetterboxdFilmsTextResponseParams]) -> str: ...
    @overload
    async def films(self, **params: Unpack[LetterboxdFilmsDefaultParams]) -> LetterboxdFilmsResponse: ...
    @overload
    async def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersTextResponseParams]) -> str: ...
    @overload
    async def films_filters(self, **params: Unpack[LetterboxdFilmsFiltersDefaultParams]) -> LetterboxdFilmsFiltersResponse: ...
    @overload
    async def list(self, **params: Unpack[LetterboxdListStreamParams]) -> BinaryIO: ...
    @overload
    async def list(self, **params: Unpack[LetterboxdListTextResponseParams]) -> str: ...
    @overload
    async def list(self, **params: Unpack[LetterboxdListDefaultParams]) -> LetterboxdListResponse: ...
    @overload
    async def lists(self, **params: Unpack[LetterboxdListsStreamParams]) -> BinaryIO: ...
    @overload
    async def lists(self, **params: Unpack[LetterboxdListsTextResponseParams]) -> str: ...
    @overload
    async def lists(self, **params: Unpack[LetterboxdListsDefaultParams]) -> LetterboxdListsResponse: ...
    @overload
    async def member(self, **params: Unpack[LetterboxdMemberStreamParams]) -> BinaryIO: ...
    @overload
    async def member(self, **params: Unpack[LetterboxdMemberTextResponseParams]) -> str: ...
    @overload
    async def member(self, **params: Unpack[LetterboxdMemberDefaultParams]) -> LetterboxdMemberResponse: ...
    @overload
    async def member_diary(self, **params: Unpack[LetterboxdMemberDiaryStreamParams]) -> BinaryIO: ...
    @overload
    async def member_diary(self, **params: Unpack[LetterboxdMemberDiaryTextResponseParams]) -> str: ...
    @overload
    async def member_diary(self, **params: Unpack[LetterboxdMemberDiaryDefaultParams]) -> LetterboxdMemberDiaryResponse: ...
    @overload
    async def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityTextResponseParams]) -> str: ...
    @overload
    async def member_film_activity(self, **params: Unpack[LetterboxdMemberFilmActivityDefaultParams]) -> LetterboxdMemberFilmActivityResponse: ...
    @overload
    async def member_films(self, **params: Unpack[LetterboxdMemberFilmsStreamParams]) -> BinaryIO: ...
    @overload
    async def member_films(self, **params: Unpack[LetterboxdMemberFilmsTextResponseParams]) -> str: ...
    @overload
    async def member_films(self, **params: Unpack[LetterboxdMemberFilmsDefaultParams]) -> LetterboxdMemberFilmsResponse: ...
    @overload
    async def member_followers(self, **params: Unpack[LetterboxdMemberFollowersStreamParams]) -> BinaryIO: ...
    @overload
    async def member_followers(self, **params: Unpack[LetterboxdMemberFollowersTextResponseParams]) -> str: ...
    @overload
    async def member_followers(self, **params: Unpack[LetterboxdMemberFollowersDefaultParams]) -> LetterboxdMemberFollowersResponse: ...
    @overload
    async def member_following(self, **params: Unpack[LetterboxdMemberFollowingStreamParams]) -> BinaryIO: ...
    @overload
    async def member_following(self, **params: Unpack[LetterboxdMemberFollowingTextResponseParams]) -> str: ...
    @overload
    async def member_following(self, **params: Unpack[LetterboxdMemberFollowingDefaultParams]) -> LetterboxdMemberFollowingResponse: ...
    @overload
    async def member_lists(self, **params: Unpack[LetterboxdMemberListsStreamParams]) -> BinaryIO: ...
    @overload
    async def member_lists(self, **params: Unpack[LetterboxdMemberListsTextResponseParams]) -> str: ...
    @overload
    async def member_lists(self, **params: Unpack[LetterboxdMemberListsDefaultParams]) -> LetterboxdMemberListsResponse: ...
    @overload
    async def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistStreamParams]) -> BinaryIO: ...
    @overload
    async def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistTextResponseParams]) -> str: ...
    @overload
    async def member_watchlist(self, **params: Unpack[LetterboxdMemberWatchlistDefaultParams]) -> LetterboxdMemberWatchlistResponse: ...
    @overload
    async def options(self, **params: Unpack[LetterboxdOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def options(self, **params: Unpack[LetterboxdOptionsTextResponseParams]) -> str: ...
    @overload
    async def options(self, **params: Unpack[LetterboxdOptionsDefaultParams]) -> LetterboxdOptionsResponse: ...
    @overload
    async def person(self, **params: Unpack[LetterboxdPersonStreamParams]) -> BinaryIO: ...
    @overload
    async def person(self, **params: Unpack[LetterboxdPersonTextResponseParams]) -> str: ...
    @overload
    async def person(self, **params: Unpack[LetterboxdPersonDefaultParams]) -> LetterboxdPersonResponse: ...
    @overload
    async def popular(self, **params: Unpack[LetterboxdPopularStreamParams]) -> BinaryIO: ...
    @overload
    async def popular(self, **params: Unpack[LetterboxdPopularTextResponseParams]) -> str: ...
    @overload
    async def popular(self, **params: Unpack[LetterboxdPopularDefaultParams]) -> LetterboxdPopularResponse: ...
    @overload
    async def search(self, **params: Unpack[LetterboxdSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[LetterboxdSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[LetterboxdSearchDefaultParams]) -> LetterboxdSearchResponse: ...

LetterboxdFilmDefaultParams = TypedDict('LetterboxdFilmDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

LetterboxdFilmTextResponseParams = TypedDict('LetterboxdFilmTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

LetterboxdFilmStreamParams = TypedDict('LetterboxdFilmStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

LetterboxdFilmMembersDefaultParams = TypedDict('LetterboxdFilmMembersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'type': NotRequired[Literal['members', 'fans', 'likes']],
    'sort': NotRequired[Literal['date', 'date-earliest', 'name', 'popular']],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdFilmMembersTextResponseParams = TypedDict('LetterboxdFilmMembersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'type': NotRequired[Literal['members', 'fans', 'likes']],
    'sort': NotRequired[Literal['date', 'date-earliest', 'name', 'popular']],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdFilmMembersStreamParams = TypedDict('LetterboxdFilmMembersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'type': NotRequired[Literal['members', 'fans', 'likes']],
    'sort': NotRequired[Literal['date', 'date-earliest', 'name', 'popular']],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdFilmRatingHistogramDefaultParams = TypedDict('LetterboxdFilmRatingHistogramDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

LetterboxdFilmRatingHistogramTextResponseParams = TypedDict('LetterboxdFilmRatingHistogramTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

LetterboxdFilmRatingHistogramStreamParams = TypedDict('LetterboxdFilmRatingHistogramStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

LetterboxdFilmReviewsDefaultParams = TypedDict('LetterboxdFilmReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['activity', 'added', 'added-earliest', 'entry-rating', 'entry-rating-lowest']],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdFilmReviewsTextResponseParams = TypedDict('LetterboxdFilmReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['activity', 'added', 'added-earliest', 'entry-rating', 'entry-rating-lowest']],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdFilmReviewsStreamParams = TypedDict('LetterboxdFilmReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['activity', 'added', 'added-earliest', 'entry-rating', 'entry-rating-lowest']],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdFilmSimilarDefaultParams = TypedDict('LetterboxdFilmSimilarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'limit': NotRequired[int],
}, total=False)

LetterboxdFilmSimilarTextResponseParams = TypedDict('LetterboxdFilmSimilarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'limit': NotRequired[int],
}, total=False)

LetterboxdFilmSimilarStreamParams = TypedDict('LetterboxdFilmSimilarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'limit': NotRequired[int],
}, total=False)

LetterboxdFilmsDefaultParams = TypedDict('LetterboxdFilmsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort': NotRequired[Literal['popular', 'name', 'release', 'release-earliest', 'rating', 'rating-lowest', 'shortest', 'longest']],
    'period': NotRequired[Literal['day', 'week', 'month', 'year']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'year': NotRequired[str],
    'upcoming': NotRequired[bool],
    'service': NotRequired[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

LetterboxdFilmsTextResponseParams = TypedDict('LetterboxdFilmsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort': NotRequired[Literal['popular', 'name', 'release', 'release-earliest', 'rating', 'rating-lowest', 'shortest', 'longest']],
    'period': NotRequired[Literal['day', 'week', 'month', 'year']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'year': NotRequired[str],
    'upcoming': NotRequired[bool],
    'service': NotRequired[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

LetterboxdFilmsStreamParams = TypedDict('LetterboxdFilmsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort': NotRequired[Literal['popular', 'name', 'release', 'release-earliest', 'rating', 'rating-lowest', 'shortest', 'longest']],
    'period': NotRequired[Literal['day', 'week', 'month', 'year']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'year': NotRequired[str],
    'upcoming': NotRequired[bool],
    'service': NotRequired[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

LetterboxdFilmsFiltersDefaultParams = TypedDict('LetterboxdFilmsFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LetterboxdFilmsFiltersTextResponseParams = TypedDict('LetterboxdFilmsFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LetterboxdFilmsFiltersStreamParams = TypedDict('LetterboxdFilmsFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LetterboxdListDefaultParams = TypedDict('LetterboxdListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdListTextResponseParams = TypedDict('LetterboxdListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdListStreamParams = TypedDict('LetterboxdListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdListsDefaultParams = TypedDict('LetterboxdListsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'period': NotRequired[Literal['week', 'month', 'year']],
    'page': NotRequired[int],
}, total=False)

LetterboxdListsTextResponseParams = TypedDict('LetterboxdListsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'period': NotRequired[Literal['week', 'month', 'year']],
    'page': NotRequired[int],
}, total=False)

LetterboxdListsStreamParams = TypedDict('LetterboxdListsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'period': NotRequired[Literal['week', 'month', 'year']],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberDefaultParams = TypedDict('LetterboxdMemberDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

LetterboxdMemberTextResponseParams = TypedDict('LetterboxdMemberTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

LetterboxdMemberStreamParams = TypedDict('LetterboxdMemberStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

LetterboxdMemberDiaryDefaultParams = TypedDict('LetterboxdMemberDiaryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberDiaryTextResponseParams = TypedDict('LetterboxdMemberDiaryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberDiaryStreamParams = TypedDict('LetterboxdMemberDiaryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFilmActivityDefaultParams = TypedDict('LetterboxdMemberFilmActivityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

LetterboxdMemberFilmActivityTextResponseParams = TypedDict('LetterboxdMemberFilmActivityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

LetterboxdMemberFilmActivityStreamParams = TypedDict('LetterboxdMemberFilmActivityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

LetterboxdMemberFilmsDefaultParams = TypedDict('LetterboxdMemberFilmsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'view': NotRequired[Literal['films', 'likes']],
    'sort': NotRequired[Literal['release', 'date', 'date-earliest', 'entry-rating', 'entry-rating-lowest', 'longest', 'name', 'popular', 'rated-date', 'rated-date-earliest', 'rating', 'rating-lowest', 'release-earliest', 'shortest', 'shuffle']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'service': NotRequired[str],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFilmsTextResponseParams = TypedDict('LetterboxdMemberFilmsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'view': NotRequired[Literal['films', 'likes']],
    'sort': NotRequired[Literal['release', 'date', 'date-earliest', 'entry-rating', 'entry-rating-lowest', 'longest', 'name', 'popular', 'rated-date', 'rated-date-earliest', 'rating', 'rating-lowest', 'release-earliest', 'shortest', 'shuffle']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'service': NotRequired[str],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFilmsStreamParams = TypedDict('LetterboxdMemberFilmsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'view': NotRequired[Literal['films', 'likes']],
    'sort': NotRequired[Literal['release', 'date', 'date-earliest', 'entry-rating', 'entry-rating-lowest', 'longest', 'name', 'popular', 'rated-date', 'rated-date-earliest', 'rating', 'rating-lowest', 'release-earliest', 'shortest', 'shuffle']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'service': NotRequired[str],
    'rating': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFollowersDefaultParams = TypedDict('LetterboxdMemberFollowersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFollowersTextResponseParams = TypedDict('LetterboxdMemberFollowersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFollowersStreamParams = TypedDict('LetterboxdMemberFollowersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFollowingDefaultParams = TypedDict('LetterboxdMemberFollowingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFollowingTextResponseParams = TypedDict('LetterboxdMemberFollowingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberFollowingStreamParams = TypedDict('LetterboxdMemberFollowingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberListsDefaultParams = TypedDict('LetterboxdMemberListsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberListsTextResponseParams = TypedDict('LetterboxdMemberListsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberListsStreamParams = TypedDict('LetterboxdMemberListsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberWatchlistDefaultParams = TypedDict('LetterboxdMemberWatchlistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'sort': NotRequired[Literal['added', 'added-earliest', 'name', 'popular', 'shuffle', 'release', 'release-earliest', 'rating', 'rating-lowest', 'shortest', 'longest', 'owner-diary', 'owner-diary-earliest', 'owner-rating', 'owner-rating-lowest']],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberWatchlistTextResponseParams = TypedDict('LetterboxdMemberWatchlistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'sort': NotRequired[Literal['added', 'added-earliest', 'name', 'popular', 'shuffle', 'release', 'release-earliest', 'rating', 'rating-lowest', 'shortest', 'longest', 'owner-diary', 'owner-diary-earliest', 'owner-rating', 'owner-rating-lowest']],
    'page': NotRequired[int],
}, total=False)

LetterboxdMemberWatchlistStreamParams = TypedDict('LetterboxdMemberWatchlistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'sort': NotRequired[Literal['added', 'added-earliest', 'name', 'popular', 'shuffle', 'release', 'release-earliest', 'rating', 'rating-lowest', 'shortest', 'longest', 'owner-diary', 'owner-diary-earliest', 'owner-rating', 'owner-rating-lowest']],
    'page': NotRequired[int],
}, total=False)

LetterboxdOptionsDefaultParams = TypedDict('LetterboxdOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LetterboxdOptionsTextResponseParams = TypedDict('LetterboxdOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LetterboxdOptionsStreamParams = TypedDict('LetterboxdOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LetterboxdPersonDefaultParams = TypedDict('LetterboxdPersonDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'role': NotRequired[Literal['actor', 'director', 'writer', 'producer', 'executive-producer', 'editor', 'cinematography', 'composer', 'production-design', 'art-direction', 'costume-design', 'makeup', 'sound', 'visual-effects', 'special-effects', 'stunts', 'lighting', 'set-decoration', 'additional-directing', 'additional-photography', 'assistant-director', 'camera-operator', 'story', 'songs']],
    'limit': NotRequired[int],
}, total=False)

LetterboxdPersonTextResponseParams = TypedDict('LetterboxdPersonTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'role': NotRequired[Literal['actor', 'director', 'writer', 'producer', 'executive-producer', 'editor', 'cinematography', 'composer', 'production-design', 'art-direction', 'costume-design', 'makeup', 'sound', 'visual-effects', 'special-effects', 'stunts', 'lighting', 'set-decoration', 'additional-directing', 'additional-photography', 'assistant-director', 'camera-operator', 'story', 'songs']],
    'limit': NotRequired[int],
}, total=False)

LetterboxdPersonStreamParams = TypedDict('LetterboxdPersonStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'role': NotRequired[Literal['actor', 'director', 'writer', 'producer', 'executive-producer', 'editor', 'cinematography', 'composer', 'production-design', 'art-direction', 'costume-design', 'makeup', 'sound', 'visual-effects', 'special-effects', 'stunts', 'lighting', 'set-decoration', 'additional-directing', 'additional-photography', 'assistant-director', 'camera-operator', 'story', 'songs']],
    'limit': NotRequired[int],
}, total=False)

LetterboxdPopularDefaultParams = TypedDict('LetterboxdPopularDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'period': NotRequired[Literal['day', 'week', 'month', 'year']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LetterboxdPopularTextResponseParams = TypedDict('LetterboxdPopularTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'period': NotRequired[Literal['day', 'week', 'month', 'year']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LetterboxdPopularStreamParams = TypedDict('LetterboxdPopularStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'period': NotRequired[Literal['day', 'week', 'month', 'year']],
    'genre': NotRequired[str],
    'decade': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LetterboxdSearchDefaultParams = TypedDict('LetterboxdSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'type': NotRequired[Literal['film']],
    'limit': NotRequired[int],
}, total=False)

LetterboxdSearchTextResponseParams = TypedDict('LetterboxdSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'type': NotRequired[Literal['film']],
    'limit': NotRequired[int],
}, total=False)

LetterboxdSearchStreamParams = TypedDict('LetterboxdSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'type': NotRequired[Literal['film']],
    'limit': NotRequired[int],
}, total=False)
