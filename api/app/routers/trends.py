from fastapi import APIRouter, Query, Depends
from ..services.external.google_trends import trending_queries
from ..core.auth import get_current_user

router = APIRouter()

@router.get("/google")
async def google(keyword: str = Query("skincare"), geo: str = Query("IN"), user=Depends(get_current_user)):
    data = trending_queries(keyword, geo=geo)
    return data
