require "json"
require "net/http"
require "uri"

module Crawlora
  module Letterboxd
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"letterboxd-film": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-film", "method": "GET", "params": [{"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "parasite-2019"}], "path": "/letterboxd/film/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-film-members": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-film-members", "method": "GET", "params": [{"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "caught-stealing"}, {"description": "Tab, default members", "enum": ["members", "fans", "likes"], "in": "query", "name": "type", "type": "string"}, {"description": "members and likes only; default date (newest first)", "enum": ["date", "date-earliest", "name", "popular"], "in": "query", "name": "sort", "type": "string"}, {"description": "members only: 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5 or 5; an inclusive range like 3-4.5; or none", "in": "query", "name": "rating", "type": "string", "x-example": "3.5"}, {"description": "Page number, 25 rows a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/film/{slug}/members", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["members", "fans", "likes"], "in": "query", "name": "type", "type": "string"}, {"enum": ["date", "date-earliest", "name", "popular"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "rating", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-film-rating-histogram": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-film-rating-histogram", "method": "GET", "params": [{"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "parasite-2019"}], "path": "/letterboxd/film/{slug}/rating-histogram", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-film-reviews": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-film-reviews", "method": "GET", "params": [{"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "parasite-2019"}, {"description": "Max reviews, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}, {"description": "Sort, default activity", "enum": ["activity", "added", "added-earliest", "entry-rating", "entry-rating-lowest"], "in": "query", "name": "sort", "type": "string"}, {"description": "Reviewer rating: 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5 or 5; an inclusive range like 3-4.5; or none", "in": "query", "name": "rating", "type": "string", "x-example": "4"}, {"description": "Page number, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/film/{slug}/reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["activity", "added", "added-earliest", "entry-rating", "entry-rating-lowest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "rating", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-film-similar": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-film-similar", "method": "GET", "params": [{"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "parasite-2019"}, {"description": "Max films, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/letterboxd/film/{slug}/similar", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-films": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-films", "method": "GET", "params": [{"description": "Sort, default popular", "enum": ["popular", "name", "release", "release-earliest", "rating", "rating-lowest", "shortest", "longest"], "in": "query", "name": "sort", "type": "string"}, {"description": "Popularity window, only with sort popular", "enum": ["day", "week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"description": "Genre slug from /letterboxd/films/filters", "in": "query", "name": "genre", "type": "string", "x-example": "drama"}, {"description": "Decade 1870s to 2020s", "in": "query", "name": "decade", "type": "string", "x-example": "2010s"}, {"description": "Release year 1850 to 2100", "in": "query", "name": "year", "type": "string", "x-example": "1999"}, {"description": "Only upcoming films", "in": "query", "name": "upcoming", "type": "boolean"}, {"description": "Streaming service slug from /letterboxd/films/filters", "in": "query", "name": "service", "type": "string", "x-example": "apple-tv-plus-us"}, {"description": "Production country slug from /letterboxd/films/filters", "in": "query", "name": "country", "type": "string", "x-example": "japan"}, {"description": "Primary language slug", "in": "query", "name": "language", "type": "string", "x-example": "japanese"}, {"description": "Page number, 72 films a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Max films returned from the page, 1 to 72, default 72", "in": "query", "maximum": 72, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/letterboxd/films", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["popular", "name", "release", "release-earliest", "rating", "rating-lowest", "shortest", "longest"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["day", "week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "decade", "type": "string"}, {"in": "query", "name": "year", "type": "string"}, {"in": "query", "name": "upcoming", "type": "boolean"}, {"in": "query", "name": "service", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-films-filters": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-films-filters", "method": "GET", "params": [], "path": "/letterboxd/films/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-list": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-list", "method": "GET", "params": [{"description": "Username of the list's URL owner", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "official"}, {"description": "List slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "letterboxds-top-500-films"}, {"description": "Page number, 100 films a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/list/{username}/{slug}", "pathParams": ["username", "slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-lists": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-lists", "method": "GET", "params": [{"description": "Popularity window; omit for all time", "enum": ["week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"description": "Page number, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/lists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}], "path": "/letterboxd/member/{username}", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-member-diary": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-diary", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Only entries logged in this year, 1870 to 2100", "in": "query", "maximum": 2100, "minimum": 1870, "name": "year", "type": "integer", "x-example": 2026}, {"description": "Only entries logged in this month, 1 to 12; requires year", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer", "x-example": 11}, {"description": "Page number, 50 entries a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/diary", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member-film-activity": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-film-activity", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Letterboxd film slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "caught-stealing"}], "path": "/letterboxd/member/{username}/film/{slug}/activity", "pathParams": ["username", "slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-member-films": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-films", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Grid, default films", "enum": ["films", "likes"], "in": "query", "name": "view", "type": "string"}, {"description": "Sort, default release", "enum": ["release", "date", "date-earliest", "entry-rating", "entry-rating-lowest", "longest", "name", "popular", "rated-date", "rated-date-earliest", "rating", "rating-lowest", "release-earliest", "shortest", "shuffle"], "in": "query", "name": "sort", "type": "string"}, {"description": "Genre slug from /letterboxd/films/filters", "in": "query", "name": "genre", "type": "string", "x-example": "drama"}, {"description": "Decade 1870s to 2020s", "in": "query", "name": "decade", "type": "string", "x-example": "2010s"}, {"description": "Streaming service slug from /letterboxd/films/filters", "in": "query", "name": "service", "type": "string", "x-example": "amazon-usa"}, {"description": "The member's rating: 0.5 to 5, a range like 3-4.5, or none", "in": "query", "name": "rating", "type": "string", "x-example": "4"}, {"description": "Page number, 72 films a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/films", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"enum": ["films", "likes"], "in": "query", "name": "view", "type": "string"}, {"enum": ["release", "date", "date-earliest", "entry-rating", "entry-rating-lowest", "longest", "name", "popular", "rated-date", "rated-date-earliest", "rating", "rating-lowest", "release-earliest", "shortest", "shuffle"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "decade", "type": "string"}, {"in": "query", "name": "service", "type": "string"}, {"in": "query", "name": "rating", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member-followers": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-followers", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Page number, 25 members a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/followers", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member-following": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-following", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Page number, 25 members a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/following", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member-lists": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-lists", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Page number, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/lists", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-member-watchlist": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-member-watchlist", "method": "GET", "params": [{"description": "Letterboxd username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "dave"}, {"description": "Sort: added (when added, newest first, default), added-earliest, name, popular, shuffle, release, release-earliest, rating, rating-lowest, shortest, longest, owner-diary, owner-diary-earliest, owner-rating or owner-rating-lowest", "enum": ["added", "added-earliest", "name", "popular", "shuffle", "release", "release-earliest", "rating", "rating-lowest", "shortest", "longest", "owner-diary", "owner-diary-earliest", "owner-rating", "owner-rating-lowest"], "in": "query", "name": "sort", "type": "string", "x-example": "name"}, {"description": "Page number, 28 films a page, default 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/letterboxd/member/{username}/watchlist", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"enum": ["added", "added-earliest", "name", "popular", "shuffle", "release", "release-earliest", "rating", "rating-lowest", "shortest", "longest", "owner-diary", "owner-diary-earliest", "owner-rating", "owner-rating-lowest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-options": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-options", "method": "GET", "params": [], "path": "/letterboxd/options", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "letterboxd-person": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-person", "method": "GET", "params": [{"description": "Letterboxd person slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "bong-joon-ho"}, {"description": "Credit role, default actor", "enum": ["actor", "director", "writer", "producer", "executive-producer", "editor", "cinematography", "composer", "production-design", "art-direction", "costume-design", "makeup", "sound", "visual-effects", "special-effects", "stunts", "lighting", "set-decoration", "additional-directing", "additional-photography", "assistant-director", "camera-operator", "story", "songs"], "in": "query", "name": "role", "type": "string"}, {"description": "Max films, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/letterboxd/person/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["actor", "director", "writer", "producer", "executive-producer", "editor", "cinematography", "composer", "production-design", "art-direction", "costume-design", "makeup", "sound", "visual-effects", "special-effects", "stunts", "lighting", "set-decoration", "additional-directing", "additional-photography", "assistant-director", "camera-operator", "story", "songs"], "in": "query", "name": "role", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-popular": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-popular", "method": "GET", "params": [{"description": "Popularity window, omit for all-time", "enum": ["day", "week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"description": "Genre slug filter", "in": "query", "name": "genre", "type": "string", "x-example": "mystery"}, {"description": "Decade filter, e.g. 2010s", "in": "query", "name": "decade", "type": "string", "x-example": "2010s"}, {"description": "Max films, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/letterboxd/popular", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["day", "week", "month", "year"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "genre", "type": "string"}, {"in": "query", "name": "decade", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "letterboxd-search": {"bodyParam": null, "bodyRequired": false, "id": "letterboxd-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "Parasite"}, {"description": "Optional result type filter", "enum": ["film"], "in": "query", "name": "type", "type": "string"}, {"description": "Max results, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/letterboxd/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["film"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["letterboxd-film", "letterboxd-film-members", "letterboxd-film-rating-histogram", "letterboxd-film-reviews", "letterboxd-film-similar", "letterboxd-films", "letterboxd-films-filters", "letterboxd-list", "letterboxd-lists", "letterboxd-member", "letterboxd-member-diary", "letterboxd-member-film-activity", "letterboxd-member-films", "letterboxd-member-followers", "letterboxd-member-following", "letterboxd-member-lists", "letterboxd-member-watchlist", "letterboxd-options", "letterboxd-person", "letterboxd-popular", "letterboxd-search"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-letterboxd-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('film') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-film', params, response_type: response_type)
      end
      define_method('film_members') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-film-members', params, response_type: response_type)
      end
      define_method('film_rating_histogram') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-film-rating-histogram', params, response_type: response_type)
      end
      define_method('film_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-film-reviews', params, response_type: response_type)
      end
      define_method('film_similar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-film-similar', params, response_type: response_type)
      end
      define_method('films') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-films', params, response_type: response_type)
      end
      define_method('films_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-films-filters', params, response_type: response_type)
      end
      define_method('list') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-list', params, response_type: response_type)
      end
      define_method('lists') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-lists', params, response_type: response_type)
      end
      define_method('member') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-member', params, response_type: response_type)
      end
      define_method('member_diary') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-member-diary', params, response_type: response_type)
      end
      define_method('member_film_activity') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-member-film-activity', params, response_type: response_type)
      end
      define_method('member_films') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-member-films', params, response_type: response_type)
      end
      define_method('member_followers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-member-followers', params, response_type: response_type)
      end
      define_method('member_following') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-member-following', params, response_type: response_type)
      end
      define_method('member_lists') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-member-lists', params, response_type: response_type)
      end
      define_method('member_watchlist') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-member-watchlist', params, response_type: response_type)
      end
      define_method('options') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-options', params, response_type: response_type)
      end
      define_method('person') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-person', params, response_type: response_type)
      end
      define_method('popular') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-popular', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('letterboxd-search', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
