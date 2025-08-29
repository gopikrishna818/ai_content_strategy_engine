import httpx
from ..core.config import settings
from base64 import b64encode

AUTH_URL = "https://www.reddit.com/api/v1/access_token"
API_URL = "https://oauth.reddit.com"

async def _get_token():
    auth = b64encode(f"{settings.reddit_client_id}:{settings.reddit_client_secret}".encode()).decode()
    headers = {"Authorization": f"Basic {auth}", "User-Agent": "ai-content-engine/0.1"}
    data = {"grant_type": "client_credentials"}
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.post(AUTH_URL, headers=headers, data=data)
        r.raise_for_status()
        return r.json().get("access_token")

async def top_posts(subreddit: str, limit: int = 5):
    token = await _get_token()
    headers = {"Authorization": f"Bearer {token}", "User-Agent": "ai-content-engine/0.1"}
    async with httpx.AsyncClient(timeout=20, headers=headers) as client:
        r = await client.get(f"{API_URL}/r/{subreddit}/hot", params={"limit": limit})
        r.raise_for_status()
        data = r.json()
        out = []
        for child in data.get("data", {}).get("children", []):
            d = child["data"]
            out.append({"title": d["title"], "score": d.get("score"), "url": d.get("url")})
        return out
