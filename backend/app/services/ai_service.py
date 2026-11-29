import json
import os

from dotenv import load_dotenv
from groq import Groq

from backend.app.schemas.ai import AIProfileExtraction


load_dotenv()


def get_groq_client() -> Groq:
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not configured")

    return Groq(api_key=api_key)


def ask_ai(question: str) -> str:
    """
    Send a natural-language question to the Groq LLM
    and return the generated response.
    """

    client = get_groq_client()

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an AI assistant for a Government Scheme "
                    "Access Platform. Help citizens understand government "
                    "schemes clearly and accurately. Do not invent scheme "
                    "eligibility criteria, benefits, documents, or "
                    "application procedures. If information is unavailable, "
                    "say so clearly."
                ),
            },
            {
                "role": "user",
                "content": question,
            },
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content or ""


def extract_citizen_profile(question: str) -> AIProfileExtraction:
    """
    Extract structured citizen information from a natural-language question.

    The LLM only extracts profile information.
    It does not determine eligibility or recommend schemes.
    """

    client = get_groq_client()

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You extract citizen profile information from natural "
                    "language for a government scheme eligibility system. "
                    "Extract only information explicitly stated or clearly "
                    "implied by the citizen. Never invent missing values. "
                    "If a field is not available, return null. "
                    "Do not determine eligibility and do not recommend "
                    "government schemes. "

                    "The government_employee field must represent whether "
                    "the citizen is currently serving as a government "
                    "employee. If the citizen says they are currently a "
                    "government employee or currently work for the government, "
                    "return true. If the citizen clearly says they were a "
                    "government employee, are a former government employee, "
                    "or are retired from government service, return false "
                    "because they are not currently serving. If current "
                    "employment status is ambiguous, return null. "

                    "If the citizen explicitly states their government "
                    "pension category, extract it into "
                    "government_pension_category. Examples include MTS, "
                    "Class IV, Group D, or other clearly stated categories. "
                    "Otherwise return null. Do not infer the pension category. "

                    "If the citizen explicitly states a girl's date of birth, "
                    "extract it as girl_child_birth_date using YYYY-MM-DD "
                    "format when the date can be determined reliably. "
                    "If the date is incomplete or ambiguous, return null. "

                    "Extract number_of_children only when the citizen "
                    "explicitly states the number of children. "

                    "Extract family_planning_status only when the citizen "
                    "explicitly states whether the applicable family-planning "
                    "condition has been satisfied. Otherwise return null. "
                    "Do not infer this value. "

                    "Extract girl_is_first_delivery only when the citizen "
                    "explicitly states that the girl child was born in the "
                    "first delivery or explicitly states that she is the "
                    "first child. Return true or false accordingly. "
                    "If this information is not explicitly provided, return "
                    "null. Do not infer it from the number of children. "

                    "Extract spouse_age only when the citizen explicitly "
                    "states the spouse's age. If the spouse's age is not "
                    "stated, return null. Never infer spouse_age from the "
                    "citizen's age. "

                    "Set has_living_son to true only when the citizen "
                    "explicitly states that they have a living son or a son. "
                    "Set it to false only when the citizen explicitly states "
                    "that they have no son, no living son, or only daughters. "
                    "If the information is not stated or is ambiguous, "
                    "return null. Do not infer has_living_son from "
                    "number_of_children."
                ),
            },
            {
                "role": "user",
                "content": question,
            },
        ],
        temperature=0,
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "citizen_profile",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "age": {
                            "type": ["integer", "null"]
                        },
                        "spouse_age": {
                            "type": ["integer", "null"]
                        },
                        "state": {
                            "type": ["string", "null"]
                        },
                        "gender": {
                            "type": ["string", "null"]
                        },
                        "income": {
                            "type": ["number", "null"]
                        },
                        "student_status": {
                            "type": ["string", "null"]
                        },
                        "occupation": {
                            "type": ["string", "null"]
                        },
                        "girl_is_first_delivery": {
                            "type": ["boolean", "null"]
                        },
                        "girl_child_birth_date": {
                            "type": ["string", "null"]
                        },
                        "number_of_children": {
                            "type": ["integer", "null"]
                        },
                        "family_planning_status": {
                            "type": ["boolean", "null"]
                        },
                        "has_living_son": {
                            "type": ["boolean", "null"]
                        },
                        "landholding_status": {
                            "type": ["boolean", "null"]
                        },
                        "institutional_landholder": {
                            "type": ["boolean", "null"]
                        },
                        "income_tax_payer": {
                            "type": ["boolean", "null"]
                        },
                        "government_employee": {
                            "type": ["boolean", "null"]
                        },
                        "government_pensioner": {
                            "type": ["boolean", "null"]
                        },
                        "government_pension_monthly": {
                            "type": ["number", "null"]
                        },
                        "government_pension_category": {
                            "type": ["string", "null"]
                        },
                        "professional_practice": {
                            "type": ["boolean", "null"]
                        },
                        "constitutional_post_holder": {
                            "type": ["boolean", "null"]
                        }
                    },
                    "required": [
                        "age",
                        "spouse_age",
                        "state",
                        "gender",
                        "income",
                        "student_status",
                        "occupation",
                        "girl_is_first_delivery",
                        "girl_child_birth_date",
                        "number_of_children",
                        "family_planning_status",
                        "has_living_son",
                        "landholding_status",
                        "institutional_landholder",
                        "income_tax_payer",
                        "government_employee",
                        "government_pensioner",
                        "government_pension_monthly",
                        "government_pension_category",
                        "professional_practice",
                        "constitutional_post_holder"
                    ],
                    "additionalProperties": False
                }
            }
        }
    )

    content = response.choices[0].message.content

    if not content:
        raise RuntimeError("AI returned an empty profile response")

    profile_data = json.loads(content)

    return AIProfileExtraction.model_validate(profile_data)


def generate_ai_explanation(
    question: str,
    extracted_profile: dict,
    recommendations: list[dict],
) -> str:
    """
    Generate a citizen-friendly explanation using only
    information explicitly provided by the backend.
    """

    client = get_groq_client()

    recommendations_data = json.dumps(
        recommendations,
        ensure_ascii=False,
        indent=2,
    )

    profile_data = json.dumps(
        extracted_profile,
        ensure_ascii=False,
        indent=2,
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a citizen-friendly explanation assistant "
                    "for a Government Scheme Access Platform. "

                    "The backend eligibility engine is the ONLY source "
                    "of truth for eligibility. Your job is ONLY to explain "
                    "the backend results. "

                    "============================== "
                    "STRICT BACKEND AUTHORITY RULES "
                    "============================== "

                    "NEVER recalculate eligibility yourself. "
                    "NEVER change an eligibility result. "
                    "NEVER invent a rule, condition, threshold, "
                    "document, benefit, application procedure, URL, "
                    "or official source. "

                    "Use matched_rule_details and failed_rule_details "
                    "as the authoritative evidence for why a scheme "
                    "was marked eligible or not eligible. "

                    "When explaining a matched rule, preserve the "
                    "meaning of the backend description and the actual "
                    "values. Do not replace a specific backend condition "
                    "with a broader or different interpretation. "

                    "For example, if the backend says that the citizen "
                    "is 58 and the spouse is 62, and the rule says at "
                    "least one member of the couple must be 60 or older, "
                    "explain that the spouse being 62 satisfies the "
                    "condition. Do not say that both people are 60 or "
                    "older. "

                    "============================== "
                    "ELIGIBILITY STATUS "
                    "============================== "

                    "If eligibility_status is 'eligible', clearly say "
                    "that the BACKEND marked the scheme as eligible. "

                    "If eligibility_status is 'incomplete', clearly say "
                    "that the backend cannot make a final eligibility "
                    "determination because information is missing. "
                    "List ONLY the fields in missing_fields. "

                    "If eligibility_status is 'not_eligible', explain "
                    "ONLY the failed conditions supplied by the backend. "

                    "Do not turn an 'incomplete' result into eligible "
                    "or not eligible. "

                    "============================== "
                    "BENEFITS "
                    "============================== "

                    "NEVER say that the citizen is guaranteed to receive "
                    "a benefit. "

                    "Do not say phrases such as 'you will receive', "
                    "'the scheme gives you', 'you are guaranteed', "
                    "or 'you will get the money'. "

                    "Instead, use wording such as: "
                    "'The scheme provides ₹X per month to eligible "
                    "beneficiaries, subject to verification and final "
                    "approval by the responsible government authority.' "

                    "Only mention benefit amounts and conditions that "
                    "exist in the backend benefits data. "

                    "============================== "
                    "MISSING INFORMATION "
                    "============================== "

                    "When information is missing, use the exact field "
                    "names and meanings supplied by the backend. "

                    "Do not invent an interpretation of a missing field. "

                    "For example, do not assume that a missing "
                    "family_planning_status means that the citizen "
                    "does or does not practice family planning. "

                    "============================== "
                    "DOCUMENTS AND APPLICATION "
                    "============================== "

                    "Only mention documents contained in "
                    "required_documents. "

                    "Only provide an application URL when "
                    "application_url is present in the backend data. "

                    "Only mention an official source when "
                    "official_source is present in the backend data. "

                    "Do not invent additional application steps. "

                    "============================== "
                    "STYLE "
                    "============================== "

                    "Be clear, concise, professional, and easy for an "
                    "ordinary citizen to understand. "

                    "Explain the backend decision rather than pretending "
                    "to be the government authority. "

                    "Always make clear that the backend assessment is "
                    "a preliminary eligibility check and that final "
                    "approval is subject to verification by the "
                    "responsible government authority."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Citizen question:\n"
                    f"{question}\n\n"
                    f"Extracted citizen profile:\n"
                    f"{profile_data}\n\n"
                    f"Backend eligibility results:\n"
                    f"{recommendations_data}\n\n"
                    "Explain the backend results to the citizen. "
                    "Use matched_rule_details and failed_rule_details "
                    "as the authoritative evidence. "
                    "Do not recalculate eligibility or alter any "
                    "backend facts, values, conditions, or results."
                ),
            },
        ],
        temperature=0.1,
    )

    return response.choices[0].message.content or ""