import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class LetterboxdClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  film(params: OperationParamsMap["letterboxd-film"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filmMembers(params: OperationParamsMap["letterboxd-film-members"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filmRatingHistogram(params: OperationParamsMap["letterboxd-film-rating-histogram"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filmReviews(params: OperationParamsMap["letterboxd-film-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filmSimilar(params: OperationParamsMap["letterboxd-film-similar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  films(params?: OperationParamsMap["letterboxd-films"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filmsFilters(params?: OperationParamsMap["letterboxd-films-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  list(params: OperationParamsMap["letterboxd-list"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  lists(params?: OperationParamsMap["letterboxd-lists"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  member(params: OperationParamsMap["letterboxd-member"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  memberDiary(params: OperationParamsMap["letterboxd-member-diary"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  memberFilmActivity(params: OperationParamsMap["letterboxd-member-film-activity"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  memberFilms(params: OperationParamsMap["letterboxd-member-films"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  memberFollowers(params: OperationParamsMap["letterboxd-member-followers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  memberFollowing(params: OperationParamsMap["letterboxd-member-following"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  memberLists(params: OperationParamsMap["letterboxd-member-lists"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  memberWatchlist(params: OperationParamsMap["letterboxd-member-watchlist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  options(params?: OperationParamsMap["letterboxd-options"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  person(params: OperationParamsMap["letterboxd-person"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  popular(params?: OperationParamsMap["letterboxd-popular"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["letterboxd-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  film(params: OperationParamsMap["letterboxd-film"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filmMembers(params: OperationParamsMap["letterboxd-film-members"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filmRatingHistogram(params: OperationParamsMap["letterboxd-film-rating-histogram"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filmReviews(params: OperationParamsMap["letterboxd-film-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filmSimilar(params: OperationParamsMap["letterboxd-film-similar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  films(params?: OperationParamsMap["letterboxd-films"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filmsFilters(params?: OperationParamsMap["letterboxd-films-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  list(params: OperationParamsMap["letterboxd-list"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  lists(params?: OperationParamsMap["letterboxd-lists"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  member(params: OperationParamsMap["letterboxd-member"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  memberDiary(params: OperationParamsMap["letterboxd-member-diary"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  memberFilmActivity(params: OperationParamsMap["letterboxd-member-film-activity"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  memberFilms(params: OperationParamsMap["letterboxd-member-films"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  memberFollowers(params: OperationParamsMap["letterboxd-member-followers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  memberFollowing(params: OperationParamsMap["letterboxd-member-following"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  memberLists(params: OperationParamsMap["letterboxd-member-lists"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  memberWatchlist(params: OperationParamsMap["letterboxd-member-watchlist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  options(params?: OperationParamsMap["letterboxd-options"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  person(params: OperationParamsMap["letterboxd-person"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  popular(params?: OperationParamsMap["letterboxd-popular"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["letterboxd-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  film(...args: OperationRequestArgs<"letterboxd-film">): Promise<OperationResponseMap["letterboxd-film"]>;
  filmMembers(...args: OperationRequestArgs<"letterboxd-film-members">): Promise<OperationResponseMap["letterboxd-film-members"]>;
  filmRatingHistogram(...args: OperationRequestArgs<"letterboxd-film-rating-histogram">): Promise<OperationResponseMap["letterboxd-film-rating-histogram"]>;
  filmReviews(...args: OperationRequestArgs<"letterboxd-film-reviews">): Promise<OperationResponseMap["letterboxd-film-reviews"]>;
  filmSimilar(...args: OperationRequestArgs<"letterboxd-film-similar">): Promise<OperationResponseMap["letterboxd-film-similar"]>;
  films(...args: OperationRequestArgs<"letterboxd-films">): Promise<OperationResponseMap["letterboxd-films"]>;
  filmsFilters(...args: OperationRequestArgs<"letterboxd-films-filters">): Promise<OperationResponseMap["letterboxd-films-filters"]>;
  list(...args: OperationRequestArgs<"letterboxd-list">): Promise<OperationResponseMap["letterboxd-list"]>;
  lists(...args: OperationRequestArgs<"letterboxd-lists">): Promise<OperationResponseMap["letterboxd-lists"]>;
  member(...args: OperationRequestArgs<"letterboxd-member">): Promise<OperationResponseMap["letterboxd-member"]>;
  memberDiary(...args: OperationRequestArgs<"letterboxd-member-diary">): Promise<OperationResponseMap["letterboxd-member-diary"]>;
  memberFilmActivity(...args: OperationRequestArgs<"letterboxd-member-film-activity">): Promise<OperationResponseMap["letterboxd-member-film-activity"]>;
  memberFilms(...args: OperationRequestArgs<"letterboxd-member-films">): Promise<OperationResponseMap["letterboxd-member-films"]>;
  memberFollowers(...args: OperationRequestArgs<"letterboxd-member-followers">): Promise<OperationResponseMap["letterboxd-member-followers"]>;
  memberFollowing(...args: OperationRequestArgs<"letterboxd-member-following">): Promise<OperationResponseMap["letterboxd-member-following"]>;
  memberLists(...args: OperationRequestArgs<"letterboxd-member-lists">): Promise<OperationResponseMap["letterboxd-member-lists"]>;
  memberWatchlist(...args: OperationRequestArgs<"letterboxd-member-watchlist">): Promise<OperationResponseMap["letterboxd-member-watchlist"]>;
  options(...args: OperationRequestArgs<"letterboxd-options">): Promise<OperationResponseMap["letterboxd-options"]>;
  person(...args: OperationRequestArgs<"letterboxd-person">): Promise<OperationResponseMap["letterboxd-person"]>;
  popular(...args: OperationRequestArgs<"letterboxd-popular">): Promise<OperationResponseMap["letterboxd-popular"]>;
  search(...args: OperationRequestArgs<"letterboxd-search">): Promise<OperationResponseMap["letterboxd-search"]>;
}
export { LetterboxdClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default LetterboxdClient;
