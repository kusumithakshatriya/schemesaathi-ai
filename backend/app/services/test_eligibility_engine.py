from types import SimpleNamespace

from backend.app.services.eligibility_engine import evaluate_scheme


def test_eligible_citizen():
    rules = [
        SimpleNamespace(
            field="age",
            operator=">=",
            value="18",
            description="Applicant must be at least 18 years old",
        ),
        SimpleNamespace(
            field="annual_income",
            operator="<=",
            value="300000",
            description="Annual income must not exceed ₹3 lakh",
        ),
        SimpleNamespace(
            field="state",
            operator="==",
            value="Madhya Pradesh",
            description="Applicant must be a resident of Madhya Pradesh",
        ),
    ]

    citizen = {
        "age": 24,
        "annual_income": 180000,
        "state": "Madhya Pradesh",
    }

    result = evaluate_scheme(citizen, rules)

    assert result["eligible"] is True
    assert result["matched_rules"] == 3
    assert result["failed_rules"] == 0
    assert result["missing_fields"] == []
    assert result["score"] == 1.0


def test_ineligible_citizen():
    rules = [
        SimpleNamespace(
            field="age",
            operator=">=",
            value="18",
            description="Applicant must be at least 18 years old",
        ),
        SimpleNamespace(
            field="annual_income",
            operator="<=",
            value="300000",
            description="Annual income must not exceed ₹3 lakh",
        ),
    ]

    citizen = {
        "age": 24,
        "annual_income": 500000,
    }

    result = evaluate_scheme(citizen, rules)

    assert result["eligible"] is False
    assert result["matched_rules"] == 1
    assert result["failed_rules"] == 1
    assert result["score"] == 0.5


def test_missing_field():
    rules = [
        SimpleNamespace(
            field="age",
            operator=">=",
            value="18",
            description="Applicant must be at least 18 years old",
        ),
        SimpleNamespace(
            field="state",
            operator="==",
            value="Madhya Pradesh",
            description="Applicant must be a resident of Madhya Pradesh",
        ),
    ]

    citizen = {
        "age": 24,
    }

    result = evaluate_scheme(citizen, rules)

    assert result["eligible"] is False
    assert "state" in result["missing_fields"]
def test_ladli_laxmi_first_delivery_exception():
    rules = [
        SimpleNamespace(
            scheme_id=8,
            field="state",
            operator="==",
            value="Madhya Pradesh",
            description="State",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="girl_child_birth_date",
            operator=">=",
            value="2006-01-01",
            description="Birth date",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="number_of_children",
            operator="<=",
            value="2",
            description="Children",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="family_planning_status",
            operator="==",
            value="true",
            description="Family planning",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="income_tax_payer",
            operator="==",
            value="false",
            description="Income tax",
        ),
    ]

    citizen = {
        "state": "Madhya Pradesh",
        "girl_child_birth_date": "2010-06-15",
        "girl_is_first_delivery": True,
        "number_of_children": 2,
        "family_planning_status": False,
        "income_tax_payer": False,
    }

    result = evaluate_scheme(citizen, rules)

    assert result["eligible"] is True
    assert result["eligibility_status"] == "eligible"
    assert result["matched_rules"] == 5
    assert result["failed_rules"] == 0
    assert result["score"] == 1.0


def test_ladli_laxmi_family_planning_required_when_exception_does_not_apply():
    rules = [
        SimpleNamespace(
            scheme_id=8,
            field="state",
            operator="==",
            value="Madhya Pradesh",
            description="State",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="girl_child_birth_date",
            operator=">=",
            value="2006-01-01",
            description="Birth date",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="number_of_children",
            operator="<=",
            value="2",
            description="Children",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="family_planning_status",
            operator="==",
            value="true",
            description="Family planning",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="income_tax_payer",
            operator="==",
            value="false",
            description="Income tax",
        ),
    ]

    citizen = {
        "state": "Madhya Pradesh",
        "girl_child_birth_date": "2010-06-15",
        "girl_is_first_delivery": False,
        "number_of_children": 2,
        "family_planning_status": False,
        "income_tax_payer": False,
    }

    result = evaluate_scheme(citizen, rules)

    assert result["eligible"] is False
    assert result["eligibility_status"] == "not_eligible"
    assert result["matched_rules"] == 4
    assert result["failed_rules"] == 1
    assert result["score"] == 0.8


def test_ladli_laxmi_missing_first_delivery_status():
    rules = [
        SimpleNamespace(
            scheme_id=8,
            field="state",
            operator="==",
            value="Madhya Pradesh",
            description="State",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="girl_child_birth_date",
            operator=">=",
            value="2006-01-01",
            description="Birth date",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="number_of_children",
            operator="<=",
            value="2",
            description="Children",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="family_planning_status",
            operator="==",
            value="true",
            description="Family planning",
        ),
        SimpleNamespace(
            scheme_id=8,
            field="income_tax_payer",
            operator="==",
            value="false",
            description="Income tax",
        ),
    ]

    citizen = {
        "state": "Madhya Pradesh",
        "girl_child_birth_date": "2010-06-15",
        "girl_is_first_delivery": None,
        "number_of_children": 2,
        "family_planning_status": False,
        "income_tax_payer": False,
    }

    result = evaluate_scheme(citizen, rules)

    assert result["eligible"] is False
    assert result["eligibility_status"] == "incomplete"
    assert result["matched_rules"] == 4
    assert result["failed_rules"] == 0
    assert "girl_is_first_delivery" in result["missing_fields"]
# ============================================================
# Mukhyamantri Kanya Abhibhavak Pension Yojana Tests
# ============================================================


def test_kanya_abhibhavak_citizen_is_60_or_older():
    rules = [
        SimpleNamespace(
            scheme_id=9,
            field="state",
            operator="==",
            value="Madhya Pradesh",
            description="Citizen must be a resident of Madhya Pradesh.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="couple_age",
            operator="special",
            value="60",
            description="At least one member of the couple must be 60 or older.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="has_living_son",
            operator="==",
            value="false",
            description="Couple must have no living son.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="income_tax_payer",
            operator="==",
            value="false",
            description="Parents must not be income-tax payers.",
        ),
    ]

    profile = {
        "age": 60,
        "spouse_age": 55,
        "state": "Madhya Pradesh",
        "has_living_son": False,
        "income_tax_payer": False,
    }

    result = evaluate_scheme(
        citizen_profile=profile,
        rules=rules,
    )

    assert result["eligible"] is True
    assert result["eligibility_status"] == "eligible"
    assert result["failed_rules"] == 0
    assert result["missing_fields"] == []


def test_kanya_abhibhavak_spouse_is_60_or_older():
    rules = [
        SimpleNamespace(
            scheme_id=9,
            field="state",
            operator="==",
            value="Madhya Pradesh",
            description="Citizen must be a resident of Madhya Pradesh.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="couple_age",
            operator="special",
            value="60",
            description="At least one member of the couple must be 60 or older.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="has_living_son",
            operator="==",
            value="false",
            description="Couple must have no living son.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="income_tax_payer",
            operator="==",
            value="false",
            description="Parents must not be income-tax payers.",
        ),
    ]

    profile = {
        "age": 58,
        "spouse_age": 62,
        "state": "Madhya Pradesh",
        "has_living_son": False,
        "income_tax_payer": False,
    }

    result = evaluate_scheme(
        citizen_profile=profile,
        rules=rules,
    )

    assert result["eligible"] is True
    assert result["eligibility_status"] == "eligible"
    assert result["failed_rules"] == 0
    assert result["missing_fields"] == []


def test_kanya_abhibhavak_spouse_age_missing():
    rules = [
        SimpleNamespace(
            scheme_id=9,
            field="state",
            operator="==",
            value="Madhya Pradesh",
            description="Citizen must be a resident of Madhya Pradesh.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="couple_age",
            operator="special",
            value="60",
            description="At least one member of the couple must be 60 or older.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="has_living_son",
            operator="==",
            value="false",
            description="Couple must have no living son.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="income_tax_payer",
            operator="==",
            value="false",
            description="Parents must not be income-tax payers.",
        ),
    ]

    profile = {
        "age": 58,
        "spouse_age": None,
        "state": "Madhya Pradesh",
        "has_living_son": False,
        "income_tax_payer": False,
    }

    result = evaluate_scheme(
        citizen_profile=profile,
        rules=rules,
    )

    assert result["eligible"] is False
    assert result["eligibility_status"] == "incomplete"
    assert "spouse_age" in result["missing_fields"]
    assert result["failed_rules"] == 0


def test_kanya_abhibhavak_both_members_below_60():
    rules = [
        SimpleNamespace(
            scheme_id=9,
            field="state",
            operator="==",
            value="Madhya Pradesh",
            description="Citizen must be a resident of Madhya Pradesh.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="couple_age",
            operator="special",
            value="60",
            description="At least one member of the couple must be 60 or older.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="has_living_son",
            operator="==",
            value="false",
            description="Couple must have no living son.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="income_tax_payer",
            operator="==",
            value="false",
            description="Parents must not be income-tax payers.",
        ),
    ]

    profile = {
        "age": 55,
        "spouse_age": 58,
        "state": "Madhya Pradesh",
        "has_living_son": False,
        "income_tax_payer": False,
    }

    result = evaluate_scheme(
        citizen_profile=profile,
        rules=rules,
    )

    assert result["eligible"] is False
    assert result["eligibility_status"] == "not_eligible"
    assert result["failed_rules"] == 1
    assert result["missing_fields"] == []


def test_kanya_abhibhavak_living_son_makes_couple_ineligible():
    rules = [
        SimpleNamespace(
            scheme_id=9,
            field="state",
            operator="==",
            value="Madhya Pradesh",
            description="Citizen must be a resident of Madhya Pradesh.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="couple_age",
            operator="special",
            value="60",
            description="At least one member of the couple must be 60 or older.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="has_living_son",
            operator="==",
            value="false",
            description="Couple must have no living son.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="income_tax_payer",
            operator="==",
            value="false",
            description="Parents must not be income-tax payers.",
        ),
    ]

    profile = {
        "age": 62,
        "spouse_age": 58,
        "state": "Madhya Pradesh",
        "has_living_son": True,
        "income_tax_payer": False,
    }

    result = evaluate_scheme(
        citizen_profile=profile,
        rules=rules,
    )

    assert result["eligible"] is False
    assert result["eligibility_status"] == "not_eligible"
    assert result["failed_rules"] == 1
    assert result["missing_fields"] == []


def test_kanya_abhibhavak_living_son_information_missing():
    rules = [
        SimpleNamespace(
            scheme_id=9,
            field="state",
            operator="==",
            value="Madhya Pradesh",
            description="Citizen must be a resident of Madhya Pradesh.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="couple_age",
            operator="special",
            value="60",
            description="At least one member of the couple must be 60 or older.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="has_living_son",
            operator="==",
            value="false",
            description="Couple must have no living son.",
        ),
        SimpleNamespace(
            scheme_id=9,
            field="income_tax_payer",
            operator="==",
            value="false",
            description="Parents must not be income-tax payers.",
        ),
    ]

    profile = {
        "age": 62,
        "spouse_age": 58,
        "state": "Madhya Pradesh",
        "has_living_son": None,
        "income_tax_payer": False,
    }

    result = evaluate_scheme(
        citizen_profile=profile,
        rules=rules,
    )

    assert result["eligible"] is False
    assert result["eligibility_status"] == "incomplete"
    assert "has_living_son" in result["missing_fields"]
    assert result["failed_rules"] == 0