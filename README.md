# Home for the Holidays

Live app: https://home-for-the-holidays-counties.streamlit.app/

A Christmas-themed Streamlit capstone for FINN 43203: explore US counties using rent, employment growth and education.

## Run

Use Python 3.12. Install `requirements.txt`, then run `streamlit run streamlit_app.py` from this folder.

## Deploy on Streamlit Community Cloud

Repository: carsonwaugh/next-chapter-counties. Branch: main. Main file: streamlit_app.py. Choose Python 3.12 in advanced settings.

The repository contains only the application, its small derived county CSV, preparation notes and documentation. No raw source files, credentials, or virtual environment are published.

## Factors and scoring

- Lower monthly Zillow rent is preferred (September 2026).
- Higher percentage growth in employed residents is preferred (USDA ERS/BLS, 2018 to 2023).
- Higher share of adults ages 25–44 with some post-secondary education is preferred (County Health Rankings 2025 release, underlying ACS 2019–2023).

A fixed complete-case universe of 1,358 counties is used. Best-to-worst average ranks become scores: 100 * (N - rank)/(N - 1). Ties share the average rank. A weighted average of scores produces fit. Importance sliders are normalized; all-zero weights do not produce a ranking. State and rent filters do not change the percentile universe. Every county remains available for comparison, including incomplete records.

## Data and provenance

The input spine is the student's FDA-Housing county table (3,222 county equivalents). FIPS codes remain five-character text, preserving leading zeros. The new education source was downloaded December 11, 2026:

https://www.countyhealthrankings.org/sites/default/files/media/document/analytic_data2025_v3.csv

Education measure definition and reference period:
https://www.countyhealthrankings.org/health-data/community-conditions/social-and-economic-factors/education/some-college

The source's second descriptive header is excluded; national/state totals are filtered out before joining. Education is converted from a fraction to percent. Unique county keys are left-joined to the existing spine: 3,144 matched counties, 78 unmatched spine records and 8 unmatched source records (older Connecticut counties). USDA employment records are joined the same way: 3,221 matches, 1 unmatched spine county and 12 unmatched source keys. Original project scripts and detailed reports are retained locally in FDA-Housing. `data/metadata.json` contains the application audit and Benton County spot check. `data/preparation.py` documents the transformation and runs against the original local project folder with `--project-root`.

Map coordinates are internal points from the Census 2025 county gazetteer, aligned on the original spine keys. Data snapshots are fixed. Education is a new capstone factor/source, not a reused existing table field.

## Limitations

Employment growth is historical change in employed residents, not finance job vacancies. Education describes residents, not education quality. Source periods differ. Rent coverage favors larger markets. Geographic changes leave historical Connecticut codes unmatched. Missing values are never zero-filled. Household income is not presented as graduate salary, and this app does not model taxes, utilities, mortgage costs or total affordability.

## Verification

Scoring was checked using a small independently understandable example and reversed preferences. Interface checks cover initial rendering, zero weights, profiles, state filters, empty rent filters, and comparison selections. Additional verification results are in VALIDATION.md.

## Christmas design

Evergreen, cranberry and gold palette; original illustrated winter village; decorative string lights; optional gentle snowfall with reduced-motion support. Theme changes do not alter ranking logic or source data.
