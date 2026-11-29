from datetime import date
from typing import Any


SUPPORTED_OPERATORS = {
    "==",
    "!=",
    ">",
    ">=",
    "<",
    "<=",
    "in",
    "not_in",
}


def _convert_value(value: str) -> Any:
    """
    Convert rule values from database strings
    into appropriate Python types.
    """

    value = value.strip()

    # Boolean
    if value.lower() == "true":
        return True

    if value.lower() == "false":
        return False

    # Integer / Float
    try:
        if "." in value:
            return float(value)

        return int(value)

    except ValueError:
        pass

    # List
    if "," in value:
        return [item.strip().lower() for item in value.split(",")]

    # String
    return value


def evaluate_rule(
    citizen_value: Any,
    operator: str,
    rule_value: str,
) -> bool:
    """
    Evaluate a single eligibility rule.
    """

    if operator not in SUPPORTED_OPERATORS:
        raise ValueError(
            f"Unsupported operator: {operator}"
        )

    expected_value = _convert_value(rule_value)

    # Normalize strings
    if isinstance(citizen_value, str):
        citizen_value = citizen_value.strip()

    if isinstance(expected_value, str):
        if isinstance(citizen_value, str):
            citizen_value = citizen_value.lower()
            expected_value = expected_value.lower()

    if operator == "==":
        return citizen_value == expected_value

    if operator == "!=":
        return citizen_value != expected_value

    if operator == ">":
        return citizen_value > expected_value

    if operator == ">=":
        return citizen_value >= expected_value

    if operator == "<":
        return citizen_value < expected_value

    if operator == "<=":
        return citizen_value <= expected_value

    if operator == "in":
        if not isinstance(expected_value, list):
            expected_value = [expected_value]

        return str(citizen_value).lower() in expected_value

    if operator == "not_in":
        if not isinstance(expected_value, list):
            expected_value = [expected_value]

        return str(citizen_value).lower() not in expected_value

    return False


def _evaluate_pm_kisan_pension(
    citizen_profile: dict[str, Any],
) -> dict[str, Any]:
    """
    Evaluate the PM-KISAN pension-related exclusion.

    Pensioners receiving a monthly pension of ₹10,000 or more
    are excluded under the applicable PM-KISAN criteria, subject
    to the stated MTS/Class IV/Group D exception.

    Missing pension information is treated as incomplete rather
    than assumed eligible or ineligible.
    """

    pensioner = citizen_profile.get("government_pensioner")
    monthly_pension = citizen_profile.get(
        "government_pension_monthly"
    )
    pension_category = citizen_profile.get(
        "government_pension_category"
    )

    # Citizen is explicitly not a government pensioner.
    if pensioner is False:
        return {
            "status": "passed",
            "missing_fields": [],
            "reason": None,
        }

    # No pension information was provided.
    if pensioner is None:
        return {
            "status": "missing",
            "missing_fields": ["government_pensioner"],
            "reason": None,
        }

    # Pensioner status is known, but monthly pension is missing.
    if monthly_pension is None:
        return {
            "status": "missing",
            "missing_fields": ["government_pension_monthly"],
            "reason": None,
        }

    # Below the ₹10,000 threshold.
    if monthly_pension < 10000:
        return {
            "status": "passed",
            "missing_fields": [],
            "reason": None,
        }

    # At or above ₹10,000, category is required to determine
    # whether the stated exception applies.
    if pension_category is None:
        return {
            "status": "missing",
            "missing_fields": ["government_pension_category"],
            "reason": None,
        }

    normalized_category = pension_category.strip().lower()

    exception_categories = {
        "mts",
        "class iv",
        "class 4",
        "group d",
        "group-d",
        "group d employee",
        "class iv employee",
        "class 4 employee",
    }

    if normalized_category in exception_categories:
        return {
            "status": "passed",
            "missing_fields": [],
            "reason": None,
        }

    return {
        "status": "failed",
        "missing_fields": [],
        "reason": (
            "Monthly government pension is ₹10,000 or more "
            "and the stated pension category does not match "
            "the applicable MTS/Class IV/Group D exception."
        ),
    }


def _evaluate_ladli_laxmi_family_planning(
    citizen_profile: dict[str, Any],
) -> dict[str, Any]:
    """
    Evaluate the Ladli Laxmi Yojana family-planning condition.

    Under the applicable Ladli Laxmi criteria, the family-planning
    condition is not required for a girl child born in the first
    delivery on or after 1 April 2008.

    Missing information is treated as incomplete rather than
    assumed eligible or ineligible.
    """

    family_planning_status = citizen_profile.get(
        "family_planning_status"
    )
    birth_date_value = citizen_profile.get(
        "girl_child_birth_date"
    )
    first_delivery = citizen_profile.get(
        "girl_is_first_delivery"
    )

    # Family-planning condition is explicitly satisfied.
    if family_planning_status is True:
        return {
            "status": "passed",
            "missing_fields": [],
            "reason": None,
        }

    # If family-planning status is not provided, we cannot
    # determine whether the normal condition is satisfied.
    if family_planning_status is None:
        return {
            "status": "missing",
            "missing_fields": ["family_planning_status"],
            "reason": None,
        }

    # At this point family_planning_status is explicitly False.
    # Check whether the first-delivery exception applies.

    if birth_date_value is None:
        return {
            "status": "missing",
            "missing_fields": ["girl_child_birth_date"],
            "reason": None,
        }

    if first_delivery is None:
        return {
            "status": "missing",
            "missing_fields": ["girl_is_first_delivery"],
            "reason": None,
        }

    try:
        birth_date = date.fromisoformat(
            str(birth_date_value)
        )
    except ValueError:
        return {
            "status": "failed",
            "missing_fields": [],
            "reason": (
                "Girl child's birth date is not in a valid "
                "YYYY-MM-DD format."
            ),
        }

    first_delivery_cutoff = date(2008, 4, 1)

    # First-delivery exception.
    if (
        first_delivery is True
        and birth_date >= first_delivery_cutoff
    ):
        return {
            "status": "passed",
            "missing_fields": [],
            "reason": (
                "Family-planning condition is not required "
                "because the girl child was born in the first "
                "delivery on or after 1 April 2008."
            ),
        }

    # Family-planning condition is false and the exception
    # does not apply.
    return {
        "status": "failed",
        "missing_fields": [],
        "reason": (
            "Family-planning condition is not satisfied and "
            "the first-delivery exception does not apply."
        ),
    }


def _evaluate_kanya_abhibhavak_couple_age(
    citizen_profile: dict[str, Any],
) -> dict[str, Any]:
    """
    Evaluate the 60+ age condition for Mukhyamantri
    Kanya Abhibhavak Pension Yojana.

    At least one member of the couple must be 60 or older.

    The database stores this as a derived rule named
    "couple_age", while the actual citizen inputs are:
    - age
    - spouse_age
    """

    citizen_age = citizen_profile.get("age")
    spouse_age = citizen_profile.get("spouse_age")

    # Neither age is known.
    if citizen_age is None and spouse_age is None:
        return {
            "status": "missing",
            "missing_fields": [
                "age",
                "spouse_age",
            ],
            "reason": (
                "Age of the citizen or spouse is required "
                "to determine whether at least one member "
                "of the couple is 60 or older."
            ),
        }

    # Citizen is 60 or older.
    if citizen_age is not None and citizen_age >= 60:
        return {
            "status": "passed",
            "missing_fields": [],
            "reason": (
                "The citizen is 60 or older, so the couple "
                "meets the age condition."
            ),
        }

    # Spouse is 60 or older.
    if spouse_age is not None and spouse_age >= 60:
        return {
            "status": "passed",
            "missing_fields": [],
            "reason": (
                "The spouse is 60 or older, so the couple "
                "meets the age condition."
            ),
        }

    # Both ages are known and both are below 60.
    if citizen_age is not None and spouse_age is not None:
        return {
            "status": "failed",
            "missing_fields": [],
            "reason": (
                "Neither member of the couple is 60 or older."
            ),
        }

    # Citizen is below 60 but spouse age is missing.
    return {
        "status": "missing",
        "missing_fields": ["spouse_age"],
        "reason": (
            "The citizen is below 60, so the spouse's age "
            "is required to determine whether at least one "
            "member of the couple is 60 or older."
        ),
    }


def evaluate_scheme(
    citizen_profile: dict[str, Any],
    rules: list[Any],
) -> dict[str, Any]:
    """
    Evaluate a citizen against all rules
    belonging to a government scheme.
    """

    matched_rules = []
    failed_rules = []
    missing_fields = []

    pension_result = None

    # Safely determine whether these are special schemes.
    #
    # Real SQLAlchemy rules contain scheme_id.
    # SimpleNamespace objects used in unit tests may not.
    is_pm_kisan = (
        bool(rules)
        and getattr(rules[0], "scheme_id", None) == 7
    )

    is_ladli_laxmi = (
        bool(rules)
        and getattr(rules[0], "scheme_id", None) == 8
    )

    is_kanya_abhibhavak = (
        bool(rules)
        and getattr(rules[0], "scheme_id", None) == 9
    )

    # ---------------------------------------------------------
    # PM-KISAN SPECIAL PENSION CHECK
    # ---------------------------------------------------------

    if is_pm_kisan:
        pension_result = _evaluate_pm_kisan_pension(
            citizen_profile
        )

        if pension_result["status"] == "failed":
            failed_rules.append(
                {
                    "field": "government_pension",
                    "operator": "pm_kisan_pension_rule",
                    "expected": (
                        "Monthly pension below ₹10,000 "
                        "or applicable exception"
                    ),
                    "actual": {
                        "government_pensioner": citizen_profile.get(
                            "government_pensioner"
                        ),
                        "government_pension_monthly": citizen_profile.get(
                            "government_pension_monthly"
                        ),
                        "government_pension_category": citizen_profile.get(
                            "government_pension_category"
                        ),
                    },
                    "description": pension_result["reason"],
                }
            )

        elif pension_result["status"] == "missing":
            missing_fields.extend(
                pension_result["missing_fields"]
            )

    # ---------------------------------------------------------
    # GENERIC DATABASE RULES
    # ---------------------------------------------------------

    for rule in rules:

        field = rule.field

        # -----------------------------------------------------
        # KANYA ABHIBHAVAK SPECIAL AGE RULE
        # -----------------------------------------------------
        #
        # IMPORTANT:
        # This must come BEFORE the normal field-presence check
        # because "couple_age" is a derived database rule and
        # does not exist directly in citizen_profile.
        #

        if is_kanya_abhibhavak and field == "couple_age":

            kanya_result = _evaluate_kanya_abhibhavak_couple_age(
                citizen_profile
            )

            if kanya_result["status"] == "passed":

                matched_rules.append(
                    {
                        "field": field,
                        "operator": (
                            "kanya_abhibhavak_couple_age_rule"
                        ),
                        "expected": (
                            "At least one member of the couple "
                            "is 60 or older"
                        ),
                        "actual": {
                            "age": citizen_profile.get("age"),
                            "spouse_age": citizen_profile.get(
                                "spouse_age"
                            ),
                        },
                        "description": kanya_result["reason"],
                    }
                )

            elif kanya_result["status"] == "missing":

                missing_fields.extend(
                    kanya_result["missing_fields"]
                )

            else:

                failed_rules.append(
                    {
                        "field": field,
                        "operator": (
                            "kanya_abhibhavak_couple_age_rule"
                        ),
                        "expected": (
                            "At least one member of the couple "
                            "is 60 or older"
                        ),
                        "actual": {
                            "age": citizen_profile.get("age"),
                            "spouse_age": citizen_profile.get(
                                "spouse_age"
                            ),
                        },
                        "description": kanya_result["reason"],
                    }
                )

            continue

        # -----------------------------------------------------
        # NORMAL FIELD PRESENCE CHECK
        # -----------------------------------------------------

        if field not in citizen_profile:
            missing_fields.append(field)
            continue
        if citizen_profile[field] is None:
            missing_fields.append(field)
            continue

        # -----------------------------------------------------
        # LADLI LAXMI SPECIAL FAMILY-PLANNING RULE
        # -----------------------------------------------------

        if (
            is_ladli_laxmi
            and field == "family_planning_status"
        ):

            ladli_result = (
                _evaluate_ladli_laxmi_family_planning(
                    citizen_profile
                )
            )

            if ladli_result["status"] == "passed":

                matched_rules.append(
                    {
                        "field": field,
                        "operator": (
                            "ladli_laxmi_family_planning_rule"
                        ),
                        "expected": (
                            "Family planning satisfied OR "
                            "first-delivery exception applies"
                        ),
                        "actual": {
                            "family_planning_status": (
                                citizen_profile.get(
                                    "family_planning_status"
                                )
                            ),
                            "girl_child_birth_date": (
                                citizen_profile.get(
                                    "girl_child_birth_date"
                                )
                            ),
                            "girl_is_first_delivery": (
                                citizen_profile.get(
                                    "girl_is_first_delivery"
                                )
                            ),
                        },
                        "description": ladli_result["reason"],
                    }
                )

            elif ladli_result["status"] == "missing":

                missing_fields.extend(
                    ladli_result["missing_fields"]
                )

            else:

                failed_rules.append(
                    {
                        "field": field,
                        "operator": (
                            "ladli_laxmi_family_planning_rule"
                        ),
                        "expected": (
                            "Family planning satisfied OR "
                            "first-delivery exception applies"
                        ),
                        "actual": {
                            "family_planning_status": (
                                citizen_profile.get(
                                    "family_planning_status"
                                )
                            ),
                            "girl_child_birth_date": (
                                citizen_profile.get(
                                    "girl_child_birth_date"
                                )
                            ),
                            "girl_is_first_delivery": (
                                citizen_profile.get(
                                    "girl_is_first_delivery"
                                )
                            ),
                        },
                        "description": ladli_result["reason"],
                    }
                )

            continue

        # -----------------------------------------------------
        # STANDARD RULE EVALUATION
        # -----------------------------------------------------

        citizen_value = citizen_profile[field]

        try:
            passed = evaluate_rule(
                citizen_value=citizen_value,
                operator=rule.operator,
                rule_value=rule.value,
            )

        except (TypeError, ValueError) as exc:

            failed_rules.append(
                {
                    "field": field,
                    "operator": rule.operator,
                    "expected": rule.value,
                    "reason": str(exc),
                }
            )

            continue

        rule_result = {
            "field": field,
            "operator": rule.operator,
            "expected": rule.value,
            "actual": citizen_value,
            "description": rule.description,
        }

        if passed:
            matched_rules.append(rule_result)
        else:
            failed_rules.append(rule_result)

    # ---------------------------------------------------------
    # SCORE CALCULATION
    # ---------------------------------------------------------

    total_rules = len(rules)

    # PM-KISAN has one additional pension check that is not
    # stored as a normal database rule.
    pension_rule_count = (
        1 if is_pm_kisan else 0
    )

    total_evaluated_rules = (
        total_rules + pension_rule_count
    )

    passed_rules = len(matched_rules)

    # A passed PM-KISAN pension check counts as one
    # additional successfully evaluated condition.
    if (
        pension_result is not None
        and pension_result["status"] == "passed"
    ):

        passed_rules += 1

        matched_rules.append(
            {
                "field": "government_pension",
                "operator": "pm_kisan_pension_rule",
                "expected": (
                    "Monthly pension below ₹10,000 "
                    "or applicable exception"
                ),
                "actual": {
                    "government_pensioner": citizen_profile.get(
                        "government_pensioner"
                    ),
                    "government_pension_monthly": citizen_profile.get(
                        "government_pension_monthly"
                    ),
                    "government_pension_category": citizen_profile.get(
                        "government_pension_category"
                    ),
                },
                "description": (
                    "PM-KISAN pension exclusion check passed."
                ),
            }
        )

    if total_evaluated_rules == 0:
        score = 0.0
    else:
        score = (
            passed_rules
            / total_evaluated_rules
        )

    # ---------------------------------------------------------
    # ELIGIBILITY STATUS
    # ---------------------------------------------------------

    if total_rules == 0:
        eligibility_status = "incomplete"

    elif len(failed_rules) > 0:
        eligibility_status = "not_eligible"

    elif len(missing_fields) > 0:
        eligibility_status = "incomplete"

    else:
        eligibility_status = "eligible"

    # Keep the existing boolean field for compatibility
    # with the recommendation service and tests.
    eligible = (
        eligibility_status == "eligible"
    )

    return {
        "eligible": eligible,
        "eligibility_status": eligibility_status,
        "score": round(score, 2),
        "total_rules": total_evaluated_rules,
        "matched_rules": passed_rules,
        "failed_rules": len(failed_rules),
        "missing_fields": list(
            set(missing_fields)
        ),
        "matched_rule_details": matched_rules,
        "failed_rule_details": failed_rules,
    }
