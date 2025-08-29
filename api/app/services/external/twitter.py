import httpx
from ..core.config import settings

API_URL = "https://api.twitter.com/2/tweets/search/recent"

async def search_recent(query: str, max_results: int = 10):
    headers = {"Authorization": f"Bearer {settings.twitter_bearer_token}"}
    params = {"query": query, "max_results": max_results, "tweet.fields": "created_at,public_metrics"}
    async with httpx.AsyncClient(timeout=20, headers=headers) as client:
        r = await client.get(API_URL, params=params)
        r.raise_for_status()
        data = r.json()
        out = []
        for t in data.get("data", []):
            out.append({
                "id": t.get("id"), "text": t.get("text"), "created_at": t.get("created_at"),
                "retweets": t.get("public_metrics", {}).get("retweet_count", 0),
                "likes": t.get("public_metrics", {}).get("like_count", 0)
            })
        return out
