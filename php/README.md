# Crawlora Letterboxd API client for PHP (`crawlora/letterboxd`)

This PHP package calls Crawlora's hosted Letterboxd API at `https://api.crawlora.net/api/v1`. It exposes 21 endpoints covering film discovery, ratings and reviews, public member activity, lists, and people. It does not call or scrape Letterboxd directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-php-pricing)

## Install

```sh
composer require crawlora/letterboxd
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Letterboxd\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("letterboxd-search", ['q' => 'Spirited Away', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 21 API operations.

## Supported Letterboxd API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-letterboxd). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/docs/usage.md).
