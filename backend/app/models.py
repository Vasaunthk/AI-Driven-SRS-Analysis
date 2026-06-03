from sqlalchemy import Column, Integer, String, Float, DateTime, Text, JSON, ForeignKey
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    reset_token = Column(String, nullable=True, index=True)
    reset_token_expiration = Column(DateTime, nullable=True)

class AnalysisHistory(Base):
    __tablename__ = "analysis_history"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True) # nullable=True allows compatibility if we decided not to wipe DB, but we wiped it anyway.
    project_name = Column(String, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Document info
    old_version_name = Column(String)
    new_version_name = Column(String)
    
    # Context
    complexity = Column(Float)
    module = Column(String)
    team_size = Column(Integer)
    sprint_velocity = Column(Integer)
    
    # NLP Metrics (counts)
    added_count = Column(Integer)
    deleted_count = Column(Integer)
    modified_count = Column(Integer)

    # Full requirement arrays stored as JSON  ← NEW
    added_requirements = Column(JSON, default=list)
    deleted_requirements = Column(JSON, default=list)
    modified_requirements = Column(JSON, default=list)     # list of {old, new, similarity}
    
    # Predicted Metrics
    risk_level = Column(String)
    volatility = Column(Float)
    cost_increase_pct = Column(Float)
    time_delay_days = Column(Float)
    affected_module = Column(String)
    
    # AI Insight
    ai_insights = Column(Text)
