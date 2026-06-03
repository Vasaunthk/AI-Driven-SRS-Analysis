from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional, Any
from pydantic import BaseModel
from datetime import datetime

from app.database import get_db
from app.models import AnalysisHistory

router = APIRouter()

# ── Pydantic Schemas ──────────────────────────────────────

class HistoryListItem(BaseModel):
    id: int
    project_name: str
    created_at: datetime
    versions_compared: str
    risk_score: str

    class Config:
        from_attributes = True

class AnalysisHistoryResponse(BaseModel):
    id: int
    project_name: str
    old_version_name: str
    new_version_name: str
    created_at: datetime
    risk_level: str
    volatility: float
    cost_increase_pct: float
    time_delay_days: float
    added_count: int
    deleted_count: int
    modified_count: int
    # Full requirement arrays (may be None for old records created before this feature)
    added_requirements: Optional[List[str]] = []
    deleted_requirements: Optional[List[str]] = []
    modified_requirements: Optional[List[Any]] = []
    ai_insights: str

    class Config:
        from_attributes = True


# ── Endpoints ─────────────────────────────────────────────

from app.api.auth import get_current_user
from app.models import User

@router.get("/", response_model=List[HistoryListItem])
def read_history(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """
    Fetch all historical analyses for the dashboard's History tab for the current user.
    """
    histories = (
        db.query(AnalysisHistory)
        .filter(AnalysisHistory.user_id == current_user.id)
        .order_by(AnalysisHistory.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    result = []
    for h in histories:
        versions_compared = (
            f"{h.old_version_name} → {h.new_version_name}"
            if h.old_version_name and h.new_version_name
            else "Unknown → Unknown"
        )
        if len(versions_compared) > 35:
            versions_compared = "Updated Version"

        result.append({
            "id": h.id,
            "project_name": h.project_name or "Unnamed Project",
            "created_at": h.created_at,
            "versions_compared": versions_compared,
            "risk_score": h.risk_level or "Unknown",
        })

    return result


@router.get("/{history_id}", response_model=AnalysisHistoryResponse)
def read_history_detail(history_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """
    Fetch a specific historical analysis in full detail, ensuring the user owns it.
    """
    h = db.query(AnalysisHistory).filter(AnalysisHistory.id == history_id, AnalysisHistory.user_id == current_user.id).first()
    if h is None:
        raise HTTPException(status_code=404, detail="Analysis report not found or unauthorized")

    return AnalysisHistoryResponse(
        id=h.id,
        project_name=h.project_name or "Unnamed Project",
        old_version_name=h.old_version_name or "—",
        new_version_name=h.new_version_name or "—",
        created_at=h.created_at,
        risk_level=h.risk_level or "Unknown",
        volatility=h.volatility or 0.0,
        cost_increase_pct=h.cost_increase_pct or 0.0,
        time_delay_days=h.time_delay_days or 0.0,
        added_count=h.added_count or 0,
        deleted_count=h.deleted_count or 0,
        modified_count=h.modified_count or 0,
        # Return full arrays; fallback to empty list if old record has None
        added_requirements=h.added_requirements or [],
        deleted_requirements=h.deleted_requirements or [],
        modified_requirements=h.modified_requirements or [],
        ai_insights=h.ai_insights or "No AI insights available.",
    )
