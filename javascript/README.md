# @crawlora-org/letterboxd — Letterboxd API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Letterboxd API.
It exposes 21 API endpoints for film discovery, ratings and reviews, public member activity, lists, and people through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-javascript-homepage). It does not run a browser or scrape Letterboxd locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Letterboxd or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-javascript-pricing)

## Install

```sh
npm install @crawlora-org/letterboxd
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { LetterboxdClient } from "@crawlora-org/letterboxd";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new LetterboxdClient({ apiKey });
const result1 = await client.search({ q: "Spirited Away", limit: 3 });
console.log(result1);
const result2 = await client.film({ slug: "spirited-away" });
console.log(result2);
```

The client also exports `Client` as an alias for `LetterboxdClient`. Operation
methods are available directly in camelCase and through the `letterboxd`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Letterboxd API endpoints

This package exposes each route below as a direct method and through the `letterboxd` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
