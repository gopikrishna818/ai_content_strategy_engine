from fastapi import APIRouter, Depends
from typing import List
from datetime import datetime
from ..db.db import db
from ..models.schemas import ProjectCreate, ProjectOut
from ..core.auth import get_current_user

router = APIRouter()

@router.post("/", response_model=ProjectOut)
async def create_project(payload: ProjectCreate, user=Depends(get_current_user)):
    owner = user.get("sub", "unknown")
    doc = {**payload.dict(), "created_at": datetime.utcnow(), "owner": owner}
    res = await db.projects.insert_one(doc)
    doc["_id"] = str(res.inserted_id)
    return doc

@router.get("/", response_model=List[ProjectOut])
async def list_projects(user=Depends(get_current_user)):
    owner = user.get("sub", "unknown")
    cur = db.projects.find({"owner": owner}).sort("created_at", -1)
    items = []
    async for p in cur:
        p["_id"] = str(p["_id"])
        items.append(p)
    return items
