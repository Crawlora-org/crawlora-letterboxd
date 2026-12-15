import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class LetterboxdClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-letterboxd-js/0.1.0" });
    this["film"] = (...args) => this.request("letterboxd-film", ...args);
    this["filmMembers"] = (...args) => this.request("letterboxd-film-members", ...args);
    this["filmRatingHistogram"] = (...args) => this.request("letterboxd-film-rating-histogram", ...args);
    this["filmReviews"] = (...args) => this.request("letterboxd-film-reviews", ...args);
    this["filmSimilar"] = (...args) => this.request("letterboxd-film-similar", ...args);
    this["films"] = (...args) => this.request("letterboxd-films", ...args);
    this["filmsFilters"] = (...args) => this.request("letterboxd-films-filters", ...args);
    this["list"] = (...args) => this.request("letterboxd-list", ...args);
    this["lists"] = (...args) => this.request("letterboxd-lists", ...args);
    this["member"] = (...args) => this.request("letterboxd-member", ...args);
    this["memberDiary"] = (...args) => this.request("letterboxd-member-diary", ...args);
    this["memberFilmActivity"] = (...args) => this.request("letterboxd-member-film-activity", ...args);
    this["memberFilms"] = (...args) => this.request("letterboxd-member-films", ...args);
    this["memberFollowers"] = (...args) => this.request("letterboxd-member-followers", ...args);
    this["memberFollowing"] = (...args) => this.request("letterboxd-member-following", ...args);
    this["memberLists"] = (...args) => this.request("letterboxd-member-lists", ...args);
    this["memberWatchlist"] = (...args) => this.request("letterboxd-member-watchlist", ...args);
    this["options"] = (...args) => this.request("letterboxd-options", ...args);
    this["person"] = (...args) => this.request("letterboxd-person", ...args);
    this["popular"] = (...args) => this.request("letterboxd-popular", ...args);
    this["search"] = (...args) => this.request("letterboxd-search", ...args);
  }
}

export { LetterboxdClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default LetterboxdClient;
