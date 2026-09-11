from datetime import datetime

from backend.app.db.database import SessionLocal
from backend.app.models import Scheme, EligibilityRule


PM_KISAN_NAME = "Pradhan Mantri Kisan Samman Nidhi (PM-KISAN)"


def seed_pm_kisan():
    db = SessionLocal()

    try:
        # Prevent duplicate PM-KISAN records
        existing_scheme = (
            db.query(Scheme)
            .filter(Scheme.name == PM_KISAN_NAME)
            .first()
        )

        if existing_scheme:
            print(
                f"PM-KISAN already exists with scheme ID "
                f"{existing_scheme.id}. No changes made."
            )
            return

        scheme = Scheme(
            name=PM_KISAN_NAME,
            description=(
                "Pradhan Mantri Kisan Samman Nidhi (PM-KISAN) "
                "is a Central Sector Scheme of the Government of India "
                "providing financial support of ₹6,000 per year to "
                "eligible landholding farmer families in three equal "
                "installments, subject to the scheme's eligibility "
                "conditions and exclusion criteria."
            ),
            ministry=(
                "Ministry of Agriculture & Farmers Welfare"
            ),
            category="Agriculture",
            state_scope="All India",
            benefits={
                "amount": 6000,
                "frequency": "annual",
                "installments": 3,
                "installment_amount": 2000,
                "description": (
                    "₹6,000 per year provided in three equal "
                    "installments of ₹2,000."
                ),
            },
            required_documents=[
                "Aadhaar Card",
                "Land Records / Landholding Details",
                "Bank Account Details",
            ],
            application_url=(
                "https://www.pmkisan.gov.in/"
            ),
            application_steps=[
                "Visit the official PM-KISAN portal.",
                "Use the official Farmer Registration service.",
                "Provide the required farmer and landholding information.",
                "Complete Aadhaar authentication as required by the portal.",
                "Complete eKYC as required for PM-KISAN benefits.",
                "Submit the registration/application through the official portal.",
            ],
            official_source=(
                "https://pmkisan.gov.in/"
            ),
            last_verified_at=datetime.utcnow(),
            is_active=True,
        )

        db.add(scheme)
        db.flush()

        rules = [
            EligibilityRule(
                scheme_id=scheme.id,
                field="landholding_status",
                operator="==",
                value="true",
                description=(
                    "Applicant must be a landholding farmer family "
                    "eligible under the PM-KISAN landholding criteria."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="institutional_landholder",
                operator="==",
                value="false",
                description=(
                    "Institutional landholders are excluded from "
                    "PM-KISAN benefits."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="income_tax_payer",
                operator="==",
                value="false",
                description=(
                    "Income-tax payers are excluded from PM-KISAN "
                    "benefits under the scheme criteria."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="government_employee",
                operator="==",
                value="false",
                description=(
                    "Serving government officers/employees covered "
                    "by the PM-KISAN exclusion criteria are excluded."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="professional_practice",
                operator="==",
                value="false",
                description=(
                    "Practicing registered professionals covered by "
                    "the PM-KISAN exclusion criteria are excluded."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="constitutional_post_holder",
                operator="==",
                value="false",
                description=(
                    "Persons covered by the specified constitutional "
                    "and public-office exclusion criteria are excluded."
                ),
            ),
        ]

        db.add_all(rules)

        db.commit()

        print(
            f"PM-KISAN seeded successfully with scheme ID "
            f"{scheme.id}."
        )
        print(f"Added {len(rules)} eligibility rules.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_pm_kisan()