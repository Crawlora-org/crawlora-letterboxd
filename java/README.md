# Crawlora Letterboxd API client for Java

The official Java client for Crawlora's hosted Letterboxd API. It exposes 21 endpoints covering film discovery, ratings and reviews, public member activity, lists, and people. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-letterboxd</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-java-console) to get an API key.

```java
import net.crawlora.letterboxd.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "Spirited Away"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Letterboxd API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-letterboxd/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-letterboxd)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=letterboxd-java-api-docs)
