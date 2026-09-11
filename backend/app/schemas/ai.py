from pydantic import BaseModel, Field


class AIAskRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        description="Natural-language question from the citizen",
    )

class AIProfileExtraction(BaseModel):
    age: int | None = Field(
        default=None,
        ge=0,
        le=120,
    )
    spouse_age: int | None = Field(default=None, ge=0, le=120)
    state: str | None = None
    gender: str | None = None
    income: float | None = Field(
        default=None,
        ge=0,
    )
    student_status: str | None = None
    occupation: str | None = None
    # Ladli Laxmi Yojana eligibility information
    girl_child_birth_date: str | None = None
    girl_is_first_delivery: bool | None = None
    number_of_children: int | None = Field(
        default=None,
        ge=0,
    )
    family_planning_status: bool | None = None
    has_living_son: bool | None = None

    # PM-KISAN eligibility information
    landholding_status: bool | None = None
    institutional_landholder: bool | None = None
    income_tax_payer: bool | None = None
    government_employee: bool | None = None
    government_pensioner: bool | None = None
    government_pension_monthly: float | None = Field(
    default=None,
    ge=0,
    )
    government_pension_category: str | None = None
    professional_practice: bool | None = None
    constitutional_post_holder: bool | None = None


class AIAskResponse(BaseModel):
    answer: str
    extracted_profile: dict
    recommendations: list[dict]