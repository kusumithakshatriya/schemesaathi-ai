from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.db.database import get_db
from backend.app.schemas.recommendation import CitizenProfile
from backend.app.services.recommendation_service import (
    get_scheme_recommendations,
)


router = APIRouter(
    prefix="/recommendations",
    tags=["Recommendations"],
)


@router.post("/")
def get_recommendations(
    citizen: CitizenProfile,
    db: Session = Depends(get_db),
):
    return get_scheme_recommendations(
        db=db,
        citizen_profile=citizen.model_dump(exclude_none=True),
    )