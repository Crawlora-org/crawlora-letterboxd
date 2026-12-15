import { LetterboxdClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new LetterboxdClient({ apiKey });

  const search = await client.search({ q: "Spirited Away", limit: 3 });
  console.log("search", search);
  const film = await client.film({ slug: "spirited-away" });
  console.log("film", film);
