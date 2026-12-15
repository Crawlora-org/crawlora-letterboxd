# Letterboxd clients for Crawlora

Official Crawlora client packages for the hosted Letterboxd API. Access 21 API endpoints covering film discovery, ratings and reviews, public member activity, lists, and people from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Letterboxd locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Letterboxd or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/letterboxd`](javascript/README.md)
- Python: [`crawlora-letterboxd`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-letterboxd`](go.mod)
- Ruby: [`crawlora-letterboxd`](ruby/README.md)
- Java: [`net.crawlora:crawlora-letterboxd:0.1.0`](java/README.md)
- PHP: [`crawlora/letterboxd`](php/README.md)
- Rust: [`crawlora-letterboxd`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 21 selected public Letterboxd API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/letterboxd/film/{slug}` | `letterboxd-film` | Get a Letterboxd film |
| `GET` | `/letterboxd/film/{slug}/members` | `letterboxd-film-members` | List the members who logged, favourited or liked a Letterboxd film |
| `GET` | `/letterboxd/film/{slug}/rating-histogram` | `letterboxd-film-rating-histogram` | Get a Letterboxd film's rating distribution |
| `GET` | `/letterboxd/film/{slug}/reviews` | `letterboxd-film-reviews` | Get a Letterboxd film's popular reviews |
| `GET` | `/letterboxd/film/{slug}/similar` | `letterboxd-film-similar` | Get films similar to a Letterboxd film |
| `GET` | `/letterboxd/films` | `letterboxd-films` | Browse Letterboxd films by sort and filter |
| `GET` | `/letterboxd/films/filters` | `letterboxd-films-filters` | List the Letterboxd film browse filter values |
| `GET` | `/letterboxd/list/{username}/{slug}` | `letterboxd-list` | Get a Letterboxd list and its films |
| `GET` | `/letterboxd/lists` | `letterboxd-lists` | List Letterboxd's popular lists |
| `GET` | `/letterboxd/member/{username}` | `letterboxd-member` | Get a Letterboxd member's public profile stats |
| `GET` | `/letterboxd/member/{username}/diary` | `letterboxd-member-diary` | List a Letterboxd member's film diary entries |
| `GET` | `/letterboxd/member/{username}/film/{slug}/activity` | `letterboxd-member-film-activity` | Get a Letterboxd member's activity for one film |
| `GET` | `/letterboxd/member/{username}/films` | `letterboxd-member-films` | List the films a Letterboxd member logged or liked |
| `GET` | `/letterboxd/member/{username}/followers` | `letterboxd-member-followers` | List the Letterboxd members who follow a member |
| `GET` | `/letterboxd/member/{username}/following` | `letterboxd-member-following` | List the Letterboxd members a member follows |
| `GET` | `/letterboxd/member/{username}/lists` | `letterboxd-member-lists` | List a Letterboxd member's public lists |
| `GET` | `/letterboxd/member/{username}/watchlist` | `letterboxd-member-watchlist` | List a Letterboxd member's public watchlist |
| `GET` | `/letterboxd/options` | `letterboxd-options` | List the Letterboxd filter values |
| `GET` | `/letterboxd/person/{slug}` | `letterboxd-person` | Get a Letterboxd person's filmography |
| `GET` | `/letterboxd/popular` | `letterboxd-popular` | Get a Letterboxd popularity-ranked film chart |
| `GET` | `/letterboxd/search` | `letterboxd-search` | Search Letterboxd |

## License

MIT. See [LICENSE](LICENSE).
