from .external import youtube, reddit, twitter
import asyncio

async def competitor_overview(handles: list, topic: str):
    tasks = []
    for h in handles:
        tasks.append(twitter.search_recent(f"from:{h} {topic}", max_results=5))
    yt_task = youtube.top_videos(topic, max_results=3)
    rd_task = reddit.top_posts(topic, limit=3)
    results = await asyncio.gather(*tasks, yt_task, rd_task, return_exceptions=True)
    overview = {"twitter": [], "youtube": [], "reddit": []}
    for r in results[:-2]:
        if isinstance(r, Exception): continue
        overview["twitter"].extend(r)
    if not isinstance(results[-2], Exception): overview["youtube"] = results[-2]
    if not isinstance(results[-1], Exception): overview["reddit"] = results[-1]
    return overview
