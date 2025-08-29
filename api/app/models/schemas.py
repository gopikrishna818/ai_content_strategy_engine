from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None

class ProjectOut(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    name: str
    description: Optional[str] = None
    created_at: datetime

class AnalysisRequest(BaseModel):
    text: str
    goal: Optional[str] = None

class StrategyRequest(BaseModel):
    audience: str
    topic: str
    goals: List[str] = []
    duration_days: int = 30

class TrendOut(BaseModel):
    keyword: str
    platform: str
    score: float
    metadata: Dict[str, Any] = {}
