# API Router Initialization 
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import analysis, documents, history, auth
from app.database import engine
from app import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="SRS Analysis System API", version="1.0.0")

# Configure CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict to frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(documents.router, prefix="/api/documents", tags=["Documents"])
app.include_router(analysis.router, prefix="/api/analysis", tags=["Analysis"])
app.include_router(history.router, prefix="/api/history", tags=["History"])
app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])

@app.get("/")
def health_check():
    return {"status": "ok", "message": "SRS Analysis API is running."}
