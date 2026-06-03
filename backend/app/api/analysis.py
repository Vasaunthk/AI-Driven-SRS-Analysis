from fastapi import APIRouter, HTTPException, File, UploadFile, Form, Depends
from pydantic import BaseModel
from typing import Dict, Any, Optional
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import AnalysisHistory, User
from app.api.auth import get_current_user

from app.services.nlp_engine import NLPEngine
from app.services.ml_predictor import MLPredictor
from app.services.ai_agent import AIAgent
from app.api.documents import extract_text_from_file

router = APIRouter()

nlp_engine = NLPEngine()
# Assumes models are already trained using backend/scripts/train_models.py
ml_predictor = MLPredictor()
# Assumes OpenAI key is available or will mock responses
ai_agent = AIAgent()

class AnalysisRequest(BaseModel):
    old_text: str
    new_text: str
    # Optional metadata that normally comes from the project context
    complexity_score: float = 5.0
    module: str = "Core Logic"
    team_size: int = 5
    sprint_velocity: int = 40
    project_name: str = "Unnamed Project"
    old_version_name: str = "Old Version"
    new_version_name: str = "New Version"

class AnalysisResponse(BaseModel):
    # NLP Outputs
    added_requirements: list[str]
    deleted_requirements: list[str]
    modified_requirements: list[dict]
    
    # ML and Analytics Outputs
    metrics: Dict[str, Any]
    
    # AI Explanation
    ai_insights: str

@router.post("/", response_model=AnalysisResponse)
async def analyze_srs_changes(request: AnalysisRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """
    Main endpoint for SRS Document Analysis. 
    It runs NLP change detection, feeds results to ML Pipeline for risk/cost/delay, 
    and then asks the AI Agent for insights.
    """
    try:
        # 1. NLP Text Comparison
        nlp_results = nlp_engine.compare_documents(request.old_text, request.new_text)
        
        num_added = len(nlp_results["added"])
        num_deleted = len(nlp_results["deleted"])
        num_modified = len(nlp_results["modified"])
        
        # Calculate Total Requirements (approximation from new text length)
        new_reqs = nlp_engine.segment_requirements(request.new_text)
        total_reqs = len(new_reqs) if new_reqs else (num_added + num_modified)
        
        if total_reqs == 0:
            total_reqs = 1 # avoid division by zero
            
        # Calculate avg bert similarity (mocking based on TF-IDF similarity since we used cosine similarity here)
        avg_sim = 1.0
        if num_modified > 0:
            avg_sim = sum(m["similarity"] for m in nlp_results["modified"]) / num_modified

        # 2. ML Prediction Layer
        ml_results = ml_predictor.predict_impact(
            total_requirements=total_reqs,
            added=num_added,
            deleted=num_deleted,
            modified=num_modified,
            avg_bert_similarity=avg_sim,
            complexity_score=request.complexity_score,
            module=request.module,
            team_size=request.team_size,
            sprint_velocity=request.sprint_velocity
        )

        # 3. AI Agent (LLM) Insights
        insights = ai_agent.generate_insights(
            added=num_added,
            deleted=num_deleted,
            modified=num_modified,
            volatility=ml_results["volatility"],
            risk_level=ml_results["risk_level"],
            cost_increase=ml_results["cost_increase_pct"],
            time_delay=ml_results["time_delay_days"],
            affected_module=ml_results["affected_module"]
        )

        # Save to History  (including full requirement arrays for history view)
        history_record = AnalysisHistory(
            user_id=current_user.id,
            project_name=request.project_name,
            old_version_name=request.old_version_name,
            new_version_name=request.new_version_name,
            complexity=request.complexity_score,
            module=request.module,
            team_size=request.team_size,
            sprint_velocity=request.sprint_velocity,
            added_count=num_added,
            deleted_count=num_deleted,
            modified_count=num_modified,
            # Store full requirement arrays so history view shows real text
            added_requirements=nlp_results["added"],
            deleted_requirements=nlp_results["deleted"],
            modified_requirements=nlp_results["modified"],
            risk_level=ml_results["risk_level"],
            volatility=ml_results["volatility"],
            cost_increase_pct=ml_results["cost_increase_pct"],
            time_delay_days=ml_results["time_delay_days"],
            affected_module=ml_results["affected_module"],
            ai_insights=insights
        )
        db.add(history_record)
        db.commit()

        return AnalysisResponse(
            added_requirements=nlp_results["added"],
            deleted_requirements=nlp_results["deleted"],
            modified_requirements=nlp_results["modified"],
            metrics=ml_results,
            ai_insights=insights
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/analyze_files", response_model=AnalysisResponse)
async def analyze_srs_from_files(
    old_file: UploadFile = File(...),
    new_file: UploadFile = File(...),
    project_name: str = Form("Unnamed Project"),
    complexity_score: float = Form(5.0),
    module: str = Form("Core Logic"),
    team_size: int = Form(5),
    sprint_velocity: int = Form(40),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Directly uploads two SRS documents, extracts their text, and runs the entire
    change detection + ML prediction + AI insight pipeline in one step.
    """
    try:
        old_content = await old_file.read()
        new_content = await new_file.read()
        
        old_text = extract_text_from_file(old_content, old_file.filename)
        new_text = extract_text_from_file(new_content, new_file.filename)
        
        request = AnalysisRequest(
            old_text=old_text,
            new_text=new_text,
            complexity_score=complexity_score,
            module=module,
            team_size=team_size,
            sprint_velocity=sprint_velocity,
            project_name=project_name,
            old_version_name=old_file.filename,
            new_version_name=new_file.filename
        )
        
        # Reuse the logic from the standard analysis endpoint
        return await analyze_srs_changes(request, db, current_user)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"File Analysis failed: {str(e)}")
