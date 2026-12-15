package net.crawlora.letterboxd;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Letterboxd endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 21;
    public static final List<String> OPERATION_IDS = List.of(
            "letterboxd-film",
            "letterboxd-film-members",
            "letterboxd-film-rating-histogram",
            "letterboxd-film-reviews",
            "letterboxd-film-similar",
            "letterboxd-films",
            "letterboxd-films-filters",
            "letterboxd-list",
            "letterboxd-lists",
            "letterboxd-member",
            "letterboxd-member-diary",
            "letterboxd-member-film-activity",
            "letterboxd-member-films",
            "letterboxd-member-followers",
            "letterboxd-member-following",
            "letterboxd-member-lists",
            "letterboxd-member-watchlist",
            "letterboxd-options",
            "letterboxd-person",
            "letterboxd-popular",
            "letterboxd-search"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("letterboxd-film", new Operation("letterboxd-film", "GET", "/letterboxd/film/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-film-members", new Operation("letterboxd-film-members", "GET", "/letterboxd/film/{slug}/members", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("members", "fans", "likes"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("date", "date-earliest", "name", "popular"), "csv")), Map.entry("rating", new Param("rating", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-film-rating-histogram", new Operation("letterboxd-film-rating-histogram", "GET", "/letterboxd/film/{slug}/rating-histogram", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-film-reviews", new Operation("letterboxd-film-reviews", "GET", "/letterboxd/film/{slug}/reviews", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("activity", "added", "added-earliest", "entry-rating", "entry-rating-lowest"), "csv")), Map.entry("rating", new Param("rating", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-film-similar", new Operation("letterboxd-film-similar", "GET", "/letterboxd/film/{slug}/similar", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-films", new Operation("letterboxd-films", "GET", "/letterboxd/films", Map.ofEntries(Map.entry("sort", new Param("sort", "query", false, "string", List.of("popular", "name", "release", "release-earliest", "rating", "rating-lowest", "shortest", "longest"), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("day", "week", "month", "year"), "csv")), Map.entry("genre", new Param("genre", "query", false, "string", List.of(), "csv")), Map.entry("decade", new Param("decade", "query", false, "string", List.of(), "csv")), Map.entry("year", new Param("year", "query", false, "string", List.of(), "csv")), Map.entry("upcoming", new Param("upcoming", "query", false, "boolean", List.of(), "csv")), Map.entry("service", new Param("service", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-films-filters", new Operation("letterboxd-films-filters", "GET", "/letterboxd/films/filters", Map.of(), List.of("application/json")));
        operations.put("letterboxd-list", new Operation("letterboxd-list", "GET", "/letterboxd/list/{username}/{slug}", Map.ofEntries(Map.entry("username", new Param("username", "path", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-lists", new Operation("letterboxd-lists", "GET", "/letterboxd/lists", Map.ofEntries(Map.entry("period", new Param("period", "query", false, "string", List.of("week", "month", "year"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-member", new Operation("letterboxd-member", "GET", "/letterboxd/member/{username}", Map.ofEntries(Map.entry("username", new Param("username", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-member-diary", new Operation("letterboxd-member-diary", "GET", "/letterboxd/member/{username}/diary", Map.ofEntries(Map.entry("username", new Param("username", "path", true, "string", List.of(), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("month", new Param("month", "query", false, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-member-film-activity", new Operation("letterboxd-member-film-activity", "GET", "/letterboxd/member/{username}/film/{slug}/activity", Map.ofEntries(Map.entry("username", new Param("username", "path", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-member-films", new Operation("letterboxd-member-films", "GET", "/letterboxd/member/{username}/films", Map.ofEntries(Map.entry("username", new Param("username", "path", true, "string", List.of(), "csv")), Map.entry("view", new Param("view", "query", false, "string", List.of("films", "likes"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("release", "date", "date-earliest", "entry-rating", "entry-rating-lowest", "longest", "name", "popular", "rated-date", "rated-date-earliest", "rating", "rating-lowest", "release-earliest", "shortest", "shuffle"), "csv")), Map.entry("genre", new Param("genre", "query", false, "string", List.of(), "csv")), Map.entry("decade", new Param("decade", "query", false, "string", List.of(), "csv")), Map.entry("service", new Param("service", "query", false, "string", List.of(), "csv")), Map.entry("rating", new Param("rating", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-member-followers", new Operation("letterboxd-member-followers", "GET", "/letterboxd/member/{username}/followers", Map.ofEntries(Map.entry("username", new Param("username", "path", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-member-following", new Operation("letterboxd-member-following", "GET", "/letterboxd/member/{username}/following", Map.ofEntries(Map.entry("username", new Param("username", "path", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-member-lists", new Operation("letterboxd-member-lists", "GET", "/letterboxd/member/{username}/lists", Map.ofEntries(Map.entry("username", new Param("username", "path", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-member-watchlist", new Operation("letterboxd-member-watchlist", "GET", "/letterboxd/member/{username}/watchlist", Map.ofEntries(Map.entry("username", new Param("username", "path", true, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("added", "added-earliest", "name", "popular", "shuffle", "release", "release-earliest", "rating", "rating-lowest", "shortest", "longest", "owner-diary", "owner-diary-earliest", "owner-rating", "owner-rating-lowest"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-options", new Operation("letterboxd-options", "GET", "/letterboxd/options", Map.of(), List.of("application/json")));
        operations.put("letterboxd-person", new Operation("letterboxd-person", "GET", "/letterboxd/person/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("role", new Param("role", "query", false, "string", List.of("actor", "director", "writer", "producer", "executive-producer", "editor", "cinematography", "composer", "production-design", "art-direction", "costume-design", "makeup", "sound", "visual-effects", "special-effects", "stunts", "lighting", "set-decoration", "additional-directing", "additional-photography", "assistant-director", "camera-operator", "story", "songs"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-popular", new Operation("letterboxd-popular", "GET", "/letterboxd/popular", Map.ofEntries(Map.entry("period", new Param("period", "query", false, "string", List.of("day", "week", "month", "year"), "csv")), Map.entry("genre", new Param("genre", "query", false, "string", List.of(), "csv")), Map.entry("decade", new Param("decade", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("letterboxd-search", new Operation("letterboxd-search", "GET", "/letterboxd/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("film"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Letterboxd operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object film(Map<String, ?> params) { return request("letterboxd-film", params); }
    public Object filmMembers(Map<String, ?> params) { return request("letterboxd-film-members", params); }
    public Object filmRatingHistogram(Map<String, ?> params) { return request("letterboxd-film-rating-histogram", params); }
    public Object filmReviews(Map<String, ?> params) { return request("letterboxd-film-reviews", params); }
    public Object filmSimilar(Map<String, ?> params) { return request("letterboxd-film-similar", params); }
    public Object films(Map<String, ?> params) { return request("letterboxd-films", params); }
    public Object filmsFilters(Map<String, ?> params) { return request("letterboxd-films-filters", params); }
    public Object list(Map<String, ?> params) { return request("letterboxd-list", params); }
    public Object lists(Map<String, ?> params) { return request("letterboxd-lists", params); }
    public Object member(Map<String, ?> params) { return request("letterboxd-member", params); }
    public Object memberDiary(Map<String, ?> params) { return request("letterboxd-member-diary", params); }
    public Object memberFilmActivity(Map<String, ?> params) { return request("letterboxd-member-film-activity", params); }
    public Object memberFilms(Map<String, ?> params) { return request("letterboxd-member-films", params); }
    public Object memberFollowers(Map<String, ?> params) { return request("letterboxd-member-followers", params); }
    public Object memberFollowing(Map<String, ?> params) { return request("letterboxd-member-following", params); }
    public Object memberLists(Map<String, ?> params) { return request("letterboxd-member-lists", params); }
    public Object memberWatchlist(Map<String, ?> params) { return request("letterboxd-member-watchlist", params); }
    public Object options(Map<String, ?> params) { return request("letterboxd-options", params); }
    public Object person(Map<String, ?> params) { return request("letterboxd-person", params); }
    public Object popular(Map<String, ?> params) { return request("letterboxd-popular", params); }
    public Object search(Map<String, ?> params) { return request("letterboxd-search", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
