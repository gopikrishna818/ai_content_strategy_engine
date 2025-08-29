import httpx
from ..core.config import settings

BASE = "https://www.googleapis.com/youtube/v3"

async def top_videos(query: str, max_results: int = 5):
    params = {"part": "snippet", "q": query, "type": "video", "maxResults": max_results, "key": settings.youtube_api_key}
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.get(f"{BASE}/search", params=params)
        r.raise_for_status()
        data = r.json()
        out = []
        for item in data.get("items", []):
            out.append({
                "title": item["snippet"]["title"],
                "channel": item["snippet"]["channelTitle"],
                "publishedAt": item["snippet"]["publishedAt"],
                "videoId": item["id"].get("videoId") or item["id"].get("kind")
            })
        return out
