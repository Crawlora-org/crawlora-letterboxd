# crawlora-letterboxd — Letterboxd API client for Python

Python client for Crawlora's hosted Letterboxd API. It exposes 21 API endpoints covering film discovery, ratings and reviews, public member activity, lists, and people. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-python-homepage); the package does not run a browser or scrape
Letterboxd locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Letterboxd or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-python-pricing)

## Install

```sh
python -m pip install crawlora-letterboxd
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_letterboxd import LetterboxdClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with LetterboxdClient(api_key=api_key) as client:
    result_1 = client.search(q='Spirited Away', limit=3)
    print(result_1)
    result_2 = client.film(slug='spirited-away')
    print(result_2)
```

The package also exports `Client` as an alias for `LetterboxdClient`. Operation
methods are available directly in snake_case and through the `letterboxd`
group. The async package client is `AsyncLetterboxdClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_letterboxd import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='Spirited Away', limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/examples/python.py) for a complete usage example.

## Supported Letterboxd API endpoints

This package exposes every route below through direct snake_case methods and the `letterboxd` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
