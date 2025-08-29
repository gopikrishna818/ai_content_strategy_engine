from fastapi import APIRouter, Depends
from ..models.schemas import AnalysisRequest
from ..services.nlp.analysis import analyze_text
from ..core.auth import get_current_user

router = APIRouter()

@router.post("")
async def analyze(payload: AnalysisRequest, user=Depends(get_current_user)):
    res = analyze_text(payload.text, payload.goal)
    return {"analysis": res}
