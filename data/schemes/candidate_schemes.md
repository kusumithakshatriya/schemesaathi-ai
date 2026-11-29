# Initial Real Government Scheme Dataset

## Objective

The first production-oriented dataset will contain a small number of
carefully verified government schemes covering different citizen
profiles.

## Initial Target

| # | Scheme | Primary Citizen Profile | Status |
|---|---|---|---|
| 1 | Pradhan Mantri Kisan Samman Nidhi (PM-KISAN) | Farmer | Verified and implemented |
| 2 | Ladli Laxmi Yojana, Madhya Pradesh | Girl child / Family | To be verified |
| 3 | Student-focused government scholarship | Student | To be selected and verified |
| 4 | Senior-citizen welfare scheme | Senior Citizen | To be selected and verified |
| 5 | Women-focused Madhya Pradesh scheme | Women | To be selected and verified |

## Selection Rules

Every scheme must:

- Have an identifiable official government source.
- Have clearly documented eligibility criteria.
- Have an official application or information portal where available.
- Have benefits that can be represented in the database.
- Have eligibility criteria that can be converted into reliable backend rules.
- Clearly identify its geographical scope.
- Record the date of verification.

## Important

No scheme should be inserted into the production recommendation
dataset solely because it appears in a third-party article.

Official government information must be used to verify the scheme.

---

## Scheme 2 — Chief Minister Ladli Laxmi Yojana

### Verification Status

Official government source identified and reviewed.

### Official Source

Madhya Pradesh Government CM Helpline Scheme Database

### Department

Women and Child Development Department

### Government Level

State Government — Madhya Pradesh

### Scheme Type

State-sponsored beneficiary scheme

### Official Scheme Portal

https://ladlilaxmi.mp.gov.in

### Initial Eligibility Information

- Girl child born on or after 1 January 2006.
- Parents should be native residents of Madhya Pradesh.
- For general cases, parents should have two or fewer children.
- Applicable family-planning conditions must be satisfied in relevant cases.
- Parents should not be income-tax payers.
- The official source documents several special cases and exceptions.

### Application Information

Eligible applicants can apply through:
- Internet service / cyber cafe
- Lok Seva Kendra
- Anganwadi worker

### Officially Listed Documents

- Photograph of the girl with mother/father
- Madhya Pradesh domicile/local residence proof or specified parent/family identification proof
- Girl child's birth certificate
- Immunization card

### Benefits

The official government source describes:
- Online registration certificate value of ₹1,43,000
- Stage-based scholarship benefits
- Additional higher-education incentive
- Final benefit subject to the scheme's stated conditions

### Verification Note

The detailed eligibility criteria include special cases and exceptions.
These must be reviewed before converting the scheme into machine-evaluable
eligibility rules.

### Status

Official source verified.
Eligibility-rule implementation: Pending.
Database insertion: Pending.

---

## Ladli Laxmi Yojana — Machine-Evaluable Eligibility

### Rules to Automate

The following conditions can be represented as structured backend
eligibility rules:

1. Girl child birth date must satisfy the scheme's stated birth-date
   condition.
2. Parent/family residence must satisfy Madhya Pradesh residency
   requirements.
3. Parents must satisfy the scheme's stated income-tax condition.
4. The family must satisfy the applicable child/family-size condition.

### Citizen Profile Fields Required

The eligibility engine will eventually require structured fields such as:

- girl_child_birth_date
- state
- income_tax_payer
- number_of_children
- family_planning_status

### Missing Information

If a required field is not provided, the system must not assume
eligibility.

The result should be:

`incomplete`

when the missing information is necessary to determine eligibility.

### Special Cases

The official scheme contains special cases and exceptions.

These should NOT be automatically implemented until each exception has
been individually verified against the official government source.

### Implementation Status

Machine-evaluable rules: Pending implementation.
Special-case handling: Pending verification.
Database insertion: Pending.