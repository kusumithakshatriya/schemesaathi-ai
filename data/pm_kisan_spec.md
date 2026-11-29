# PM-KISAN Scheme Specification

## Source

- Scheme: Pradhan Mantri Kisan Samman Nidhi (PM-KISAN)
- Official Portal: https://pmkisan.gov.in/
- Department: Department of Agriculture & Farmers Welfare
- Ministry: Ministry of Agriculture & Farmers Welfare
- Government Level: Government of India
- Source Type: Official Government Portal
- Last Verified: 2026-09-09

## Scheme Overview

PM-KISAN is a Central Sector Scheme with 100% funding from the
Government of India.

The scheme provides income support of ₹6,000 per year to eligible
landholding farmer families in three equal installments.

The scheme became operational from 1 December 2018.

The PM-KISAN definition of a farmer family is husband, wife and
minor children who own cultivable land according to the land
records of the concerned State or Union Territory.

## Category

Agriculture

## State Scope

All India

## Benefits

- Annual financial assistance of ₹6,000.
- The amount is provided in three equal installments.
- Funds are transferred directly to beneficiary bank accounts.

## Core Eligibility

The scheme is intended for landholding farmer families owning
cultivable land according to the applicable State or Union
Territory land records.

The official PM-KISAN FAQ states that a person/farmer without
landholding in their name is not eligible for the financial
benefit.

## Family Definition

A farmer family consists of:

- Husband
- Wife
- Minor children

The family must own cultivable land as recorded by the concerned
State or Union Territory.

## Exclusion Categories

The official PM-KISAN portal lists the following exclusion
categories:

1. Institutional landholders.

2. Farmer families in which one or more members are former or
   present holders of constitutional posts.

3. Former or present Ministers / State Ministers and former or
   present Members of Lok Sabha / Rajya Sabha / State Legislative
   Assemblies / State Legislative Councils.

4. Former or present Mayors of Municipal Corporations.

5. Former or present Chairpersons of District Panchayats.

6. Serving or retired officers and employees of Central or State
   Government Ministries, Offices, Departments and their field
   units, Central or State Public Sector Enterprises, attached
   offices, autonomous institutions under Government, and regular
   employees of local bodies, subject to the exclusions specified
   by the official scheme guidelines.

7. Superannuated or retired pensioners receiving monthly pension
   of ₹10,000 or more from the applicable government categories,
   subject to the exclusions specified in the official guidelines.

8. Persons who paid income tax in the last assessment year.

9. Professionals such as Doctors, Engineers, Lawyers, Chartered
   Accountants and Architects who are registered with professional
   bodies and are carrying out the profession through practice.

## Registration / Application Information

The official PM-KISAN portal provides a New Farmer Registration
facility.

The current registration process requires Aadhaar authentication
before proceeding with registration.

Official registration portal:

https://www.pmkisan.gov.in/RegistrationFormupdated.aspx

## Important Information

The PM-KISAN portal currently states that eKYC is mandatory for
registered PM-KISAN farmers.

The official portal also provides a Know Your Status facility.

## Required / Relevant Information

Official PM-KISAN documentation identifies information including:

- Name
- Age
- Gender
- Category
- Aadhaar / applicable identification information
- Bank account number
- IFSC code

Land ownership records are used for identifying eligible
landholding farmer families.

## Official Sources

Primary scheme portal:
https://pmkisan.gov.in/

Official FAQ:
https://pmkisan.gov.in/Documents/FAQPMKISAN.PDF

Official revised operational guidelines:
https://pmkisan.gov.in/Documents/RevisedPM-KISANOperationalGuidelines%28English%29.pdf

Official farmer registration:
https://www.pmkisan.gov.in/RegistrationFormupdated.aspx

## Automation Notes

The following eligibility information can potentially be represented
in the rule engine:

- Landholding status
- Institutional landholder status
- Income-tax payer status
- Government employee status
- Government pension status
- Professional practice status
- Certain public/constitutional office status

The system must not assume any of these values when the citizen has
not provided them.

If required information is missing, the eligibility result should
remain "incomplete" rather than being treated as eligible or
not eligible.

The system must not claim final government eligibility. It should
describe the result as an assessment based on the information
provided and the scheme rules stored in the platform.

## Verification Status

Status: Official-source specification prepared.

Database insertion: Not yet performed.

Eligibility rules: Not yet inserted.

Citizen profile changes: Not yet performed.