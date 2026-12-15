<?php

declare(strict_types=1);

namespace Crawlora\Letterboxd;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'letterboxd';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 21;
    public const OPERATION_IDS = ["letterboxd-film", "letterboxd-film-members", "letterboxd-film-rating-histogram", "letterboxd-film-reviews", "letterboxd-film-similar", "letterboxd-films", "letterboxd-films-filters", "letterboxd-list", "letterboxd-lists", "letterboxd-member", "letterboxd-member-diary", "letterboxd-member-film-activity", "letterboxd-member-films", "letterboxd-member-followers", "letterboxd-member-following", "letterboxd-member-lists", "letterboxd-member-watchlist", "letterboxd-options", "letterboxd-person", "letterboxd-popular", "letterboxd-search"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"letterboxd-film": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-film", "method": "GET", "params": [{"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "parasite-2019"}], "path": "/letterboxd/film/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-film-members": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-film-members", "method": "GET", "params": [{"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "caught-stealing"}, {"description": "Tab, default members", "enum": ["members", "fans", "likes"], "in": "query", "name": "type", "type": "string"}, {"description": "members and likes only; default date (newest first)", "enum": ["date", "date-earliest", "name", "popular"], "in": "query", "name": "sort", "type": "string"}, {"description": "members only: 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5 or 5; an inclusive range like 3-4.5; or none", "in": "query", "name": "rating", "type": "string", "x-example": "3.5"}, {"description": "Page number, 25 rows a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/film/{slug}/members", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["members", "fans", "likes"], "in": "query", "name": "type", "type": "string"}, {"enum": ["date", "date-earliest", "name", "popular"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "rating", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-film-rating-histogram": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-film-rating-histogram", "method": "GET", "params": [{"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "parasite-2019"}], "path": "/letterboxd/film/{slug}/rating-histogram", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-film-reviews": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-film-reviews", "method": "GET", "params": [{"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "parasite-2019"}, {"description": "Max reviews, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}, {"description": "Sort, default activity", "enum": ["activity", "added", "added-earliest", "entry-rating", "entry-rating-lowest"], "in": "query", "name": "sort", "type": "string"}, {"description": "Reviewer rating: 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5 or 5; an inclusive range like 3-4.5; or none", "in": "query", "name": "rating", "type": "string", "x-example": "4"}, {"description": "Page number, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/film/{slug}/reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["activity", "added", "added-earliest", "entry-rating", "entry-rating-lowest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "rating", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-film-similar": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-film-similar", "method": "GET", "params": [{"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "parasite-2019"}, {"description": "Max films, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/letterboxd/film/{slug}/similar", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-films": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-films", "method": "GET", "params": [{"description": "Sort, default popular", "enum": ["popular", "name", "release", "release-earliest", "rating", "rating-lowest", "shortest", "longest"], "in": "query", "name": "sort", "type": "string"}, {"description": "Popularity window, only with sort popular", "enum": ["day", "week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"description": "Genre slug from /letterboxd/films/filters", "in": "query", "name": "genre", "type": "string", "x-example": "drama"}, {"description": "Decade 1870s to 2020s", "in": "query", "name": "decade", "type": "string", "x-example": "2010s"}, {"description": "Release year 1850 to 2100", "in": "query", "name": "year", "type": "string", "x-example": "1999"}, {"description": "Only upcoming films", "in": "query", "name": "upcoming", "type": "boolean"}, {"description": "Streaming service slug from /letterboxd/films/filters", "in": "query", "name": "service", "type": "string", "x-example": "apple-tv-plus-us"}, {"description": "Production country slug from /letterboxd/films/filters", "in": "query", "name": "country", "type": "string", "x-example": "japan"}, {"description": "Primary language slug", "in": "query", "name": "language", "type": "string", "x-example": "japanese"}, {"description": "Page number, 72 films a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Max films returned from the page, 1 to 72, default 72", "in": "query", "maximum": 72, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/letterboxd/films", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["popular", "name", "release", "release-earliest", "rating", "rating-lowest", "shortest", "longest"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["day", "week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "decade", "type": "string"}, {"in": "query", "name": "year", "type": "string"}, {"in": "query", "name": "upcoming", "type": "boolean"}, {"in": "query", "name": "service", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-films-filters": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-films-filters", "method": "GET", "params": [], "path": "/letterboxd/films/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-list": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-list", "method": "GET", "params": [{"description": "Username of the list's URL owner", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "official"}, {"description": "List slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "letterboxds-top-500-films"}, {"description": "Page number, 100 films a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/list/{username}/{slug}", "pathParams": ["username", "slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-lists": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-lists", "method": "GET", "params": [{"description": "Popularity window; omit for all time", "enum": ["week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"description": "Page number, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/lists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}], "path": "/letterboxd/member/{username}", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-member-diary": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-diary", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Only entries logged in this year, 1870 to 2100", "in": "query", "maximum": 2100, "minimum": 1870, "name": "year", "type": "integer", "x-example": 2026}, {"description": "Only entries logged in this month, 1 to 12; requires year", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer", "x-example": 11}, {"description": "Page number, 50 entries a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/diary", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member-film-activity": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-film-activity", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "caught-stealing"}], "path": "/letterboxd/member/{username}/film/{slug}/activity", "pathParams": ["username", "slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-member-films": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-films", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Grid, default films", "enum": ["films", "likes"], "in": "query", "name": "view", "type": "string"}, {"description": "Sort, default release", "enum": ["release", "date", "date-earliest", "entry-rating", "entry-rating-lowest", "longest", "name", "popular", "rated-date", "rated-date-earliest", "rating", "rating-lowest", "release-earliest", "shortest", "shuffle"], "in": "query", "name": "sort", "type": "string"}, {"description": "Genre slug from /letterboxd/films/filters", "in": "query", "name": "genre", "type": "string", "x-example": "drama"}, {"description": "Decade 1870s to 2020s", "in": "query", "name": "decade", "type": "string", "x-example": "2010s"}, {"description": "Streaming service slug from /letterboxd/films/filters", "in": "query", "name": "service", "type": "string", "x-example": "amazon-usa"}, {"description": "The member's rating: 0.5 to 5, a range like 3-4.5, or none", "in": "query", "name": "rating", "type": "string", "x-example": "4"}, {"description": "Page number, 72 films a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/films", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"enum": ["films", "likes"], "in": "query", "name": "view", "type": "string"}, {"enum": ["release", "date", "date-earliest", "entry-rating", "entry-rating-lowest", "longest", "name", "popular", "rated-date", "rated-date-earliest", "rating", "rating-lowest", "release-earliest", "shortest", "shuffle"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "decade", "type": "string"}, {"in": "query", "name": "service", "type": "string"}, {"in": "query", "name": "rating", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member-followers": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-followers", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Page number, 25 members a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/followers", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member-following": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-following", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Page number, 25 members a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/following", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member-lists": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-lists", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Page number, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/lists", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member-watchlist": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-watchlist", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Sort: added (when added, newest first, default), added-earliest, name, popular, shuffle, release, release-earliest, rating, rating-lowest, shortest, longest, owner-diary, owner-diary-earliest, owner-rating or owner-rating-lowest", "enum": ["added", "added-earliest", "name", "popular", "shuffle", "release", "release-earliest", "rating", "rating-lowest", "shortest", "longest", "owner-diary", "owner-diary-earliest", "owner-rating", "owner-rating-lowest"], "in": "query", "name": "sort", "type": "string", "x-example": "name"}, {"description": "Page number, 28 films a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/watchlist", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"enum": ["added", "added-earliest", "name", "popular", "shuffle", "release", "release-earliest", "rating", "rating-lowest", "shortest", "longest", "owner-diary", "owner-diary-earliest", "owner-rating", "owner-rating-lowest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-options": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-options", "method": "GET", "params": [], "path": "/letterboxd/options", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-person": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-person", "method": "GET", "params": [{"description": "Letterboxd person slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "bong-joon-ho"}, {"description": "Credit role, default actor", "enum": ["actor", "director", "writer", "producer", "executive-producer", "editor", "cinematography", "composer", "production-design", "art-direction", "costume-design", "makeup", "sound", "visual-effects", "special-effects", "stunts", "lighting", "set-decoration", "additional-directing", "additional-photography", "assistant-director", "camera-operator", "story", "songs"], "in": "query", "name": "role", "type": "string"}, {"description": "Max films, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/letterboxd/person/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["actor", "director", "writer", "producer", "executive-producer", "editor", "cinematography", "composer", "production-design", "art-direction", "costume-design", "makeup", "sound", "visual-effects", "special-effects", "stunts", "lighting", "set-decoration", "additional-directing", "additional-photography", "assistant-director", "camera-operator", "story", "songs"], "in": "query", "name": "role", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-popular": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-popular", "method": "GET", "params": [{"description": "Popularity window, omit for all-time", "enum": ["day", "week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"description": "Genre slug filter", "in": "query", "name": "genre", "type": "string", "x-example": "mystery"}, {"description": "Decade filter, e.g. 2010s", "in": "query", "name": "decade", "type": "string", "x-example": "2010s"}, {"description": "Max films, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/letterboxd/popular", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["day", "week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "decade", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-search": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "Parasite"}, {"description": "Optional result type filter", "enum": ["film"], "in": "query", "name": "type", "type": "string"}, {"description": "Max results, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/letterboxd/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["film"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-letterboxd-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function film(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-film", $params, $responseType);
    }
    public function film_members(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-film-members", $params, $responseType);
    }
    public function film_rating_histogram(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-film-rating-histogram", $params, $responseType);
    }
    public function film_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-film-reviews", $params, $responseType);
    }
    public function film_similar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-film-similar", $params, $responseType);
    }
    public function films(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-films", $params, $responseType);
    }
    public function films_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-films-filters", $params, $responseType);
    }
    public function list(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-list", $params, $responseType);
    }
    public function lists(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-lists", $params, $responseType);
    }
    public function member(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-member", $params, $responseType);
    }
    public function member_diary(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-member-diary", $params, $responseType);
    }
    public function member_film_activity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-member-film-activity", $params, $responseType);
    }
    public function member_films(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-member-films", $params, $responseType);
    }
    public function member_followers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-member-followers", $params, $responseType);
    }
    public function member_following(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-member-following", $params, $responseType);
    }
    public function member_lists(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-member-lists", $params, $responseType);
    }
    public function member_watchlist(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-member-watchlist", $params, $responseType);
    }
    public function options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-options", $params, $responseType);
    }
    public function person(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-person", $params, $responseType);
    }
    public function popular(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-popular", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("letterboxd-search", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
