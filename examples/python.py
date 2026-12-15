import os

from crawlora_letterboxd import LetterboxdClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with LetterboxdClient(api_key=api_key) as client:
    search = client.search(q='Spirited Away', limit=3)
    print('search', search)
    film = client.film(slug='spirited-away')
    print('film', film)
