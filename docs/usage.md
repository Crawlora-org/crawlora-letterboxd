# Letterboxd API endpoint reference and client usage

This reference lists all 21 public Letterboxd API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/letterboxd`, `crawlora-letterboxd`, and `crawlora-letterboxd` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Letterboxd locally; Crawlora is independent from and not endorsed by Letterboxd or its owners.

The package tracks the public API contract revision `sha256:a23eb4a52cf212ae6a1c6d2e5a8b61dfc5e0e0c2cddba1ffb3bd60c905ccd230` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `letterboxd`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `film` | `film` | `letterboxd.film` | `GET /letterboxd/film/{slug}` | `slug` (path, required) | Get a Letterboxd film |
| `filmMembers` | `film_members` | `letterboxd.film_members` | `GET /letterboxd/film/{slug}/members` | `slug` (path, required), `type` (query, optional; values: `members`, `fans`, `likes`), `sort` (query, optional; values: `date`, `date-earliest`, `name`, `popular`), `rating` (query, optional), `page` (query, optional) | List the members who logged, favourited or liked a Letterboxd film |
| `filmRatingHistogram` | `film_rating_histogram` | `letterboxd.film_rating_histogram` | `GET /letterboxd/film/{slug}/rating-histogram` | `slug` (path, required) | Get a Letterboxd film's rating distribution |
| `filmReviews` | `film_reviews` | `letterboxd.film_reviews` | `GET /letterboxd/film/{slug}/reviews` | `slug` (path, required), `limit` (query, optional), `sort` (query, optional; values: `activity`, `added`, `added-earliest`, `entry-rating`, `entry-rating-lowest`), `rating` (query, optional), `page` (query, optional) | Get a Letterboxd film's popular reviews |
| `films` | `films` | `letterboxd.films` | `GET /letterboxd/films` | `sort` (query, optional; values: `popular`, `name`, `release`, `release-earliest`, `rating`, `rating-lowest`, `shortest`, `longest`), `period` (query, optional; values: `day`, `week`, `month`, `year`), `genre` (query, optional), `decade` (query, optional), `year` (query, optional), `upcoming` (query, optional), `service` (query, optional), `country` (query, optional), `language` (query, optional), `page` (query, optional), `limit` (query, optional) | Browse Letterboxd films by sort and filter |
| `filmsFilters` | `films_filters` | `letterboxd.films_filters` | `GET /letterboxd/films/filters` | — | List the Letterboxd film browse filter values |
| `filmSimilar` | `film_similar` | `letterboxd.film_similar` | `GET /letterboxd/film/{slug}/similar` | `slug` (path, required), `limit` (query, optional) | Get films similar to a Letterboxd film |
| `list` | `list` | `letterboxd.list` | `GET /letterboxd/list/{username}/{slug}` | `username` (path, required), `slug` (path, required), `page` (query, optional) | Get a Letterboxd list and its films |
| `lists` | `lists` | `letterboxd.lists` | `GET /letterboxd/lists` | `period` (query, optional; values: `week`, `month`, `year`), `page` (query, optional) | List Letterboxd's popular lists |
| `member` | `member` | `letterboxd.member` | `GET /letterboxd/member/{username}` | `username` (path, required) | Get a Letterboxd member's public profile stats |
| `memberDiary` | `member_diary` | `letterboxd.member_diary` | `GET /letterboxd/member/{username}/diary` | `username` (path, required), `year` (query, optional), `month` (query, optional), `page` (query, optional) | List a Letterboxd member's film diary entries |
| `memberFilmActivity` | `member_film_activity` | `letterboxd.member_film_activity` | `GET /letterboxd/member/{username}/film/{slug}/activity` | `username` (path, required), `slug` (path, required) | Get a Letterboxd member's activity for one film |
| `memberFilms` | `member_films` | `letterboxd.member_films` | `GET /letterboxd/member/{username}/films` | `username` (path, required), `view` (query, optional; values: `films`, `likes`), `sort` (query, optional; values: `release`, `date`, `date-earliest`, `entry-rating`, `entry-rating-lowest`, `longest`, `name`, `popular`, `rated-date`, `rated-date-earliest`, `rating`, `rating-lowest`, `release-earliest`, `shortest`, `shuffle`), `genre` (query, optional), `decade` (query, optional), `service` (query, optional), `rating` (query, optional), `page` (query, optional) | List the films a Letterboxd member logged or liked |
| `memberFollowers` | `member_followers` | `letterboxd.member_followers` | `GET /letterboxd/member/{username}/followers` | `username` (path, required), `page` (query, optional) | List the Letterboxd members who follow a member |
| `memberFollowing` | `member_following` | `letterboxd.member_following` | `GET /letterboxd/member/{username}/following` | `username` (path, required), `page` (query, optional) | List the Letterboxd members a member follows |
| `memberLists` | `member_lists` | `letterboxd.member_lists` | `GET /letterboxd/member/{username}/lists` | `username` (path, required), `page` (query, optional) | List a Letterboxd member's public lists |
| `memberWatchlist` | `member_watchlist` | `letterboxd.member_watchlist` | `GET /letterboxd/member/{username}/watchlist` | `username` (path, required), `sort` (query, optional; values: `added`, `added-earliest`, `name`, `popular`, `shuffle`, `release`, `release-earliest`, `rating`, `rating-lowest`, `shortest`, `longest`, `owner-diary`, `owner-diary-earliest`, `owner-rating`, `owner-rating-lowest`), `page` (query, optional) | List a Letterboxd member's public watchlist |
| `options` | `options` | `letterboxd.options` | `GET /letterboxd/options` | — | List the Letterboxd filter values |
| `person` | `person` | `letterboxd.person` | `GET /letterboxd/person/{slug}` | `slug` (path, required), `role` (query, optional; values: `actor`, `director`, `writer`, `producer`, `executive-producer`, `editor`, `cinematography`, `composer`, `production-design`, `art-direction`, `costume-design`, `makeup`, `sound`, `visual-effects`, `special-effects`, `stunts`, `lighting`, `set-decoration`, `additional-directing`, `additional-photography`, `assistant-director`, `camera-operator`, `story`, `songs`), `limit` (query, optional) | Get a Letterboxd person's filmography |
| `popular` | `popular` | `letterboxd.popular` | `GET /letterboxd/popular` | `period` (query, optional; values: `day`, `week`, `month`, `year`), `genre` (query, optional), `decade` (query, optional), `limit` (query, optional) | Get a Letterboxd popularity-ranked film chart |
| `search` | `search` | `letterboxd.search` | `GET /letterboxd/search` | `q` (query, required), `type` (query, optional; values: `film`), `limit` (query, optional) | Search Letterboxd |

## Client forms

- JavaScript: import `LetterboxdClient` (also exported as `Client`) from `@crawlora-org/letterboxd`; use `new LetterboxdClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `LetterboxdClient` (also exported as `Client`) from `crawlora_letterboxd`; use `with LetterboxdClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncLetterboxdClient`, used with `async with` and `await`.
- Rust: add `crawlora-letterboxd` with Cargo; import `Client` and the generated operation parameter struct, then call `client.letterboxd.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
