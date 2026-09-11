from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.app.db.database import get_db

from backend.app.api.eligibility import router as eligibility_router
from backend.app.routers.schemes import router as schemes_router
from backend.app.routers.recommendation import router as recommendation_router
from dotenv import load_dotenv
from backend.app.routers.ai import router as ai_router

from backend.app.models import Scheme, EligibilityRule

load_dotenv()


app = FastAPI(
    title="AI Government Scheme Access Platform",
    description="API for government scheme discovery and eligibility assistance",
    version="1.0.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Routers
app.include_router(eligibility_router)
app.include_router(schemes_router)
app.include_router(recommendation_router)
app.include_router(ai_router)


@app.get("/")
def root():
    return {
        "message": "AI Government Scheme Access Platform API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/health/database")
def database_health(
    db: Session = Depends(get_db),
):
    db.execute(text("SELECT 1"))

    return {
        "status": "healthy",
        "database": "connected",
    }