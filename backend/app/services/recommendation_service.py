from typing import Any

from sqlalchemy.orm import Session

from backend.app.models import Scheme
from backend.app.services.eligibility_engine import evaluate_scheme


def get_scheme_recommendations(
    db: Session,
    citizen_profile: dict[str, Any],
) -> list[dict[str, Any]]:
    """
    Evaluate the citizen against all active schemes
    and return schemes ranked by eligibility score.
    """

    schemes = (
        db.query(Scheme)
        .filter(Scheme.is_active.is_(True))
        .all()
    )

    recommendations = []

    for scheme in schemes:

        eligibility_result = evaluate_scheme(
            citizen_profile=citizen_profile,
            rules=scheme.eligibility_rules,
        )

        # Only recommend schemes that are either eligible
        # or potentially applicable but need more information.
        if (
            eligibility_result["eligibility_status"]
            == "not_eligible"
        ):
            continue

        recommendations.append(
            {
                "scheme_id": scheme.id,
                "scheme_name": scheme.name,
                "category": scheme.category,
                "ministry": scheme.ministry,
                "state_scope": scheme.state_scope,

                "score": eligibility_result["score"],
                "eligible": eligibility_result["eligible"],
                "eligibility_status": (
                    eligibility_result["eligibility_status"]
                ),

                "missing_fields": (
                    eligibility_result["missing_fields"]
                ),

                # Counts — kept for backward compatibility
                "matched_rules": (
                    eligibility_result["matched_rules"]
                ),
                "failed_rules": (
                    eligibility_result["failed_rules"]
                ),

                # Detailed rule-level results from the backend
                "matched_rule_details": (
                    eligibility_result["matched_rule_details"]
                ),
                "failed_rule_details": (
                    eligibility_result["failed_rule_details"]
                ),

                "benefits": scheme.benefits,
                "required_documents": (
                    scheme.required_documents
                ),
                "application_url": scheme.application_url,
                "official_source": scheme.official_source,
            }
        )

    # Highest eligibility score first
    recommendations.sort(
        key=lambda item: (
            item["eligible"],
            item["score"],
        ),
        reverse=True,
    )

    return recommendations