from datetime import datetime

from backend.app.db.database import SessionLocal
from backend.app.models.eligibility_rule import EligibilityRule
from backend.app.models.scheme import Scheme


def seed_ladli_laxmi():
    db = SessionLocal()

    try:
        # Prevent duplicate insertion
        existing_scheme = (
            db.query(Scheme)
            .filter(
                Scheme.name
                == "Mukhyamantri Ladli Laxmi Yojana"
            )
            .first()
        )

        if existing_scheme:
            print(
                "Ladli Laxmi Yojana already exists."
            )
            return

        scheme = Scheme(
            name="Mukhyamantri Ladli Laxmi Yojana",
            description=(
                "Madhya Pradesh government scheme providing "
                "financial support and education-related "
                "benefits to eligible girl children."
            ),
            ministry=(
                "Women and Child Development Department, "
                "Government of Madhya Pradesh"
            ),
            category="Women & Child Welfare",
            state_scope="Madhya Pradesh",
            benefits={
                "registration_certificate": 143000,
                "class_6": 2000,
                "class_9": 4000,
                "class_11": 6000,
                "class_12": 6000,
                "higher_education": 25000,
                "age_21": 100000,
                "description": (
                    "Financial support is provided at "
                    "different educational stages and "
                    "subject to scheme conditions."
                ),
            },
            required_documents=[
                "Girl child with parent photograph",
                "Madhya Pradesh domicile/local residence proof",
                "Parent voter ID or family ration card proof",
                "Girl child's birth certificate",
                "Immunization card",
            ],
            application_url=(
                "https://ladlilaxmi.mp.gov.in"
            ),
            official_source=(
                "https://www.cmhelpline.mp.gov.in/"
            ),
            last_verified_at=datetime.utcnow(),
            is_active=True,
            application_steps=[
                (
                    "Apply through the official Ladli Laxmi "
                    "portal, Lok Seva Kendra, or Anganwadi."
                ),
                (
                    "Provide the required girl-child and "
                    "parent/family information."
                ),
                (
                    "Submit the required documents and "
                    "complete the application process."
                ),
                (
                    "Obtain and retain the application or "
                    "registration acknowledgement."
                ),
            ],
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
                    "The parents must be native residents "
                    "of Madhya Pradesh."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="girl_child_birth_date",
                operator=">=",
                value="2006-01-01",
                description=(
                    "The girl child must be born on or "
                    "after 1 January 2006."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="number_of_children",
                operator="<=",
                value="2",
                description=(
                    "The family must generally have no "
                    "more than two children."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="family_planning_status",
                operator="==",
                value="true",
                description=(
                    "The applicable family-planning "
                    "condition must be satisfied."
                ),
            ),
            EligibilityRule(
                scheme_id=scheme.id,
                field="income_tax_payer",
                operator="==",
                value="false",
                description=(
                    "The parents must not be income-tax "
                    "payers."
                ),
            ),
        ]

        db.add_all(rules)
        db.commit()

        print(
            "Ladli Laxmi Yojana seeded successfully."
        )
        print(f"Scheme ID: {scheme.id}")
        print(f"Rules added: {len(rules)}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_ladli_laxmi()