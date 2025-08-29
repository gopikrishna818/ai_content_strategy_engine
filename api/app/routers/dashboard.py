from fastapi import APIRouter, Depends
from ..core.auth import get_current_user
from ..services.external.google_trends import trending_queries

router = APIRouter()

@router.get("")
async def overview(user=Depends(get_current_user)):
    trends = trending_queries("skincare")
    return {"kpis": {"projects": 0, "competitors": 0}, "trends": trends}
