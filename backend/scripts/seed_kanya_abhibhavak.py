from datetime import datetime

from backend.app.db.database import SessionLocal
from backend.app.models import Scheme, EligibilityRule


def seed_kanya_abhibhavak():
    db = SessionLocal()

    try:
        # Prevent duplicate seeding
        existing_scheme = (
            db.query(Scheme)
            .filter(
                Scheme.name
                == "Mukhyamantri Kanya Abhibhavak Pension Yojana"
            )
            .first()
        )

        if existing_scheme:
            print(
                f"Scheme already exists with ID: "
                f"{existing_scheme.id}"
            )
            return

        scheme = Scheme(
            name="Mukhyamantri Kanya Abhibhavak Pension Yojana",
            description=(
                "A social security pension scheme of the "
                "Government of Madhya Pradesh for eligible "
                "couples whose only children are daughters "
                "and who satisfy the prescribed age and "
                "income-tax conditions."
            ),
            ministry=(
                "Social Justice and Empowerment Department, "
                "Government of Madhya Pradesh"
            ),
            category="Social Security Pension",
            state_scope="Madhya Pradesh",
            benefits={
                "monthly_pension": 600,
                "currency": "INR",
                "frequency": "monthly",
                "description": (
                    "Eligible couples receive a pension "
                    "of ₹600 per month."
                ),
            },
            required_documents=[
                "Age proof",
                (
                    "Certificate confirming that the couple "
                    "has only daughters and no living son"
                ),
                (
                    "Affidavit confirming that the couple "
                    "is not an income-tax payer and has no son"
                ),
                "Joint photograph or individual photograph",
                (
                    "Relevant documents for widow or "
                    "deserted women, where applicable"
                ),
            ],
            application_url="https://socialjustice.mp.gov.in/",
            official_source=(
                "https://cmhelpline.mp.gov.in/"
            ),
            application_steps=[
                (
                    "Apply through the designated officer, "
                    "Gram Panchayat or Lok Seva Kendra."
                ),
                (
                    "The application can also be submitted "
                    "through the online pension portal."
                ),
                (
                    "Submit the required age, family-status "
                    "and income-tax related documents."
                ),
                (
                    "The application is processed by the "
                    "designated authority."
                ),
            ],
            last_verified_at=datetime.now(),
            is_active=True,
        )

        db.add(scheme)
        db.flush()

        rules = [
            EligibilityRule(
                scheme_id=scheme.id,
                field="state",
                operator="==",
                value="Madhya Pradesh",
                description=(
                    "The applicant must be a native resident "
                    "of Madhya Pradesh."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="couple_age",
                operator="special",
                value="60",
                description=(
                    "At least one member of the couple "
                    "must be 60 years of age or older."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="has_living_son",
                operator="==",
                value="false",
                description=(
                    "The couple must have only daughters "
                    "and no living son."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="income_tax_payer",
                operator="==",
                value="false",
                description=(
                    "The couple must not be income-tax payers."
                ),
            ),
        ]

        db.add_all(rules)
        db.commit()

        print(
            "Mukhyamantri Kanya Abhibhavak Pension Yojana "
            "seeded successfully."
        )
        print(f"Scheme ID: {scheme.id}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_kanya_abhibhavak()