# Day 2 Data Extraction Notes

## Dataset purpose

This dataset captures a small baseline set of Nigeria health indicators from authoritative sources for future analysis and application development.

## Sources used

- S001 — IARC GLOBOCAN 2024 Nigeria fact sheet
- S002 — Nigeria Demographic and Health Survey 2024
- S003 — WHO Noncommunicable diseases progress monitor 2025

## Cleaning decisions

- Counts, rates, and percentages are separate records.
- Age-standardised values are marked explicitly.
- Estimated and survey-based records are labelled separately.
- The combined HBV and HCV estimate is not recorded as hepatitis B alone.
- No identifiable patient information was used.

## Findings

- This is a baseline dataset, not a comparable historical time series.
- Cancer records show that counts, rates, and prevalence are different measures.
- Hepatitis B awareness and testing are not direct measures of disease incidence.
- The records include estimates and survey-based values, not only direct registrations.

## Limitations

- Ten records are insufficient for trend analysis.
- The dataset does not establish causation or prove that incidence is increasing.
- Some records use different age groups and definitions.
- Nigeria mortality estimates require cautious interpretation.