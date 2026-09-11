# Government Scheme Specifications

This directory contains verified specifications for government schemes
before they are inserted into the application database.

## Verification Principles

1. Prefer official government sources.
2. Do not use unofficial websites as the authoritative eligibility source.
3. Record the official scheme name exactly where possible.
4. Record the official application URL.
5. Record the official source URL.
6. Separate eligibility criteria from benefits and application information.
7. Convert only clearly machine-evaluable eligibility criteria into backend rules.
8. Do not assume missing citizen information means eligible.
9. When eligibility depends on information not provided by the citizen, mark the result as incomplete.
10. Record the date on which the scheme information was verified.

## Specification Structure

Each scheme specification should contain:

- Scheme name
- Government level
- Ministry / Department
- Category
- State scope
- Description
- Benefits
- Eligibility criteria
- Exclusion criteria
- Required documents
- Application URL
- Application steps
- Official source
- Last verified date
- Machine-evaluable fields
- Eligibility rules
- Criteria requiring additional verification

## Important

A scheme should not be inserted into the production recommendation
dataset until its official source and eligibility criteria have been
reviewed.