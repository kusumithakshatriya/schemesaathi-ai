from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.db.database import get_db
from backend.app.schemas.ai import AIAskRequest
from backend.app.schemas.recommendation import CitizenProfile
from backend.app.services.ai_service import (
    extract_citizen_profile,
    generate_ai_explanation,
)
from backend.app.services.recommendation_service import (
    get_scheme_recommendations,
)


router = APIRouter(
    prefix="/ai",
    tags=["AI Assistant"],
)


@router.post("/ask")
def ask_question(
    request: AIAskRequest,
    db: Session = Depends(get_db),
):
    """
    Extract citizen profile, evaluate eligibility using the
    backend rule engine, and generate a citizen-friendly
    AI explanation of the results.
    """

    # Step 1: Extract structured profile using AI
    extracted_profile = extract_citizen_profile(request.question)

    # Step 2: Check whether required profile information is available
    missing_fields = []

    if extracted_profile.age is None:
        missing_fields.append("age")

    if extracted_profile.state is None:
        missing_fields.append("state")

    # If required information is missing, ask the citizen for it
    if missing_fields:
        return {
            "question": request.question,
            "answer": (
                "I need a few more details to check your eligibility: "
                + ", ".join(missing_fields)
                + "."
            ),
            "extracted_profile": extracted_profile.model_dump(),
            "recommendations": [],
        }

    # Step 3: Validate the extracted data using the existing CitizenProfile
    citizen_profile = CitizenProfile(
    age=extracted_profile.age,
    spouse_age=extracted_profile.spouse_age,
    state=extracted_profile.state,
    gender=extracted_profile.gender,
    income=extracted_profile.income,
    student_status=extracted_profile.student_status,
    occupation=extracted_profile.occupation,
    girl_child_birth_date=extracted_profile.girl_child_birth_date,
    girl_is_first_delivery=extracted_profile.girl_is_first_delivery,
    number_of_children=extracted_profile.number_of_children,
    family_planning_status=extracted_profile.family_planning_status,
    has_living_son=extracted_profile.has_living_son,

    landholding_status=extracted_profile.landholding_status,
    institutional_landholder=extracted_profile.institutional_landholder,
    income_tax_payer=extracted_profile.income_tax_payer,
    government_employee=extracted_profile.government_employee,
    government_pensioner=extracted_profile.government_pensioner,
    government_pension_monthly=extracted_profile.government_pension_monthly,
    government_pension_category=extracted_profile.government_pension_category,
    professional_practice=extracted_profile.professional_practice,
    constitutional_post_holder=extracted_profile.constitutional_post_holder,
)
    # Step 4: Run the existing backend eligibility system
    recommendations = get_scheme_recommendations(
        db=db,
        citizen_profile=citizen_profile.model_dump(exclude_none=True),
    )

    # Step 5: Generate a citizen-friendly explanation
    answer = generate_ai_explanation(
        question=request.question,
        extracted_profile=citizen_profile.model_dump(
            exclude_none=True
        ),
        recommendations=recommendations,
    )

    # Step 6: Return the complete AI-assisted result
    return {
        "question": request.question,
        "answer": answer,
        "extracted_profile": citizen_profile.model_dump(
            exclude_none=True
        ),
        "recommendations": recommendations,
    }