from fastapi import APIRouter, Depends
from ..models.schemas import StrategyRequest
from ..services.nlp.strategy import generate_strategy
from ..core.auth import get_current_user
import json

router = APIRouter()

@router.post("")
async def generate(payload: StrategyRequest, user=Depends(get_current_user)):
    plan_json = generate_strategy(payload.audience, payload.topic, payload.goals, payload.duration_days)
    try:
        obj = json.loads(plan_json)
    except Exception:
        obj = {"raw": plan_json}
    return obj
