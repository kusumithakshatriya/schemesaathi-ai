from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session, selectinload

from backend.app.db.database import get_db
from backend.app.models.scheme import Scheme
from backend.app.services.eligibility_engine import evaluate_scheme


router = APIRouter(
    prefix="/eligibility",
    tags=["Eligibility"],
)


class EligibilityRequest(BaseModel):
    citizen_profile: dict[str, Any] = Field(
        ...,
        description="Citizen information used to evaluate eligibility",
    )


@router.post("/check/{scheme_id}")
def check_eligibility(
    scheme_id: int,
    request: EligibilityRequest,
    db: Session = Depends(get_db),
):
    """
    Evaluate a citizen against the eligibility rules
    of a specific government scheme.
    """

    scheme = (
        db.query(Scheme)
        .options(selectinload(Scheme.eligibility_rules))
        .filter(
            Scheme.id == scheme_id,
            Scheme.is_active.is_(True),
        )
        .first()
    )

    if not scheme:
        raise HTTPException(
            status_code=404,
            detail="Government scheme not found",
        )

    result = evaluate_scheme(
        citizen_profile=request.citizen_profile,
        rules=scheme.eligibility_rules,
    )

    return {
        "scheme_id": scheme.id,
        "scheme_name": scheme.name,
        "eligibility": result,
    }


@router.post("/check-all")
def check_all_eligibility(
    request: EligibilityRequest,
    db: Session = Depends(get_db),
):
    """
    Evaluate a citizen against all active government schemes.
    """

    # Get all active schemes and their eligibility rules
    schemes = (
        db.query(Scheme)
        .options(
            selectinload(Scheme.eligibility_rules)
        )
        .filter(
            Scheme.is_active.is_(True)
        )
        .all()
    )

    eligible_schemes = []
    ineligible_schemes = []

    # Evaluate the citizen against every scheme
    for scheme in schemes:

        result = evaluate_scheme(
            citizen_profile=request.citizen_profile,
            rules=scheme.eligibility_rules,
        )

        scheme_result = {
            "scheme_id": scheme.id,
            "scheme_name": scheme.name,
            "eligibility": result,
        }

        if result["eligible"]:
            eligible_schemes.append(scheme_result)
        else:
            ineligible_schemes.append(scheme_result)

    return {
        "citizen_profile": request.citizen_profile,
        "total_schemes_checked": len(schemes),
        "eligible_schemes": eligible_schemes,
        "ineligible_schemes": ineligible_schemes,
    }