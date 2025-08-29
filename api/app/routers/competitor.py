from fastapi import APIRouter, Query, Depends
from ..services.competitor import competitor_overview
from ..core.auth import get_current_user

router = APIRouter()

@router.get("")
async def get_competitors(handles: str = Query(..., description="comma separated handles"), topic: str = Query(""), user=Depends(get_current_user)):
    hs = [h.strip() for h in handles.split(",") if h.strip()]
    data = await competitor_overview(hs, topic)
    return data
