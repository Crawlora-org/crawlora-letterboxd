import { LetterboxdClient } from "../src/index.js";

const client = new LetterboxdClient({ apiKey: "test-key" });
void client.film({"slug": "sample"});
void client.request("letterboxd-film", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("letterboxd-film", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("letterboxd-film", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.film({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("letterboxd-film", {"slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("letterboxd-film", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.films();
void client.request("letterboxd-films");
// @ts-expect-error The selected operation requires its documented params.
void client.film();
