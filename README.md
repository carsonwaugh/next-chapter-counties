# Home for the Holidays

Live app: https://home-for-the-holidays-counties.streamlit.app/

A Christmas-village-themed Streamlit capstone for FINN 43203: explore US counties using rent, employment growth, education, climate fit and recreation.

## Run

Use Python 3.12. Install `requirements.txt`, then run `streamlit run streamlit_app.py` from this folder.

## Deploy on Streamlit Community Cloud

Repository: carsonwaugh/next-chapter-counties. Branch: main. Main file: streamlit_app.py. Choose Python 3.12 in advanced settings.

The repository contains only the application, its small derived county CSV, preparation notes and documentation. No raw source files, credentials, or virtual environment are published.

## Factors and scoring

- Lower monthly Zillow rent is preferred (September 2026).
- Higher percentage growth in employed residents is preferred (USDA ERS/BLS, 2018 to 2023).
- Higher share of adults ages 25ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã¢â‚¬Å“44 with some post-secondary education is preferred (County Health Rankings 2025 release, underlying ACS 2019ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã¢â‚¬Å“2023).

A fixed complete-case universe of 1,334 counties is used. Best-to-worst average ranks become scores: 100 * (N - rank)/(N - 1). Ties share the average rank. A weighted average of scores produces fit. Importance sliders are normalized; all-zero weights do not produce a ranking. State and rent filters do not change the percentile universe. Every county remains available for comparison, including incomplete records.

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

## Five-factor Christmas village update

The current app uses five factors. Climate fit counts months with 2015ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Å“2024 mean temperatures in the visitor's chosen inclusive Fahrenheit range (default 45ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Å“75). NOAA state identifiers are translated using the documented state table before joining. Recreation is NAICS sector 71 employer establishments in 2023 per 10,000 residents in Census 2024 population. Missing published sector records are not set to zero.

1,348 counties have all five factors and complete twelve-month temperatures. Climate preference changes recompute climate scores on that same universe. The app has a monthly climate comparison chart, original animated SVG village, light/snow controls, optional public-domain Jingle Bells synthesized locally, and five-factor contribution charts. Motion respects reduced-motion preferences; music does not autoplay. Detailed new-source provenance is in VILLAGE_DATA_NOTES.md.

Rebuild locally against the original FDA-Housing project by first running data/preparation.py --project-root PATH, then data/preparation_village.py --project-root PATH. Those preparation scripts require openpyxl for the original USDA workbook; that build-only dependency is unnecessary on Streamlit Cloud, where the prepared CSV is used. Raw source files stay outside this public repo.

## Current six-factor version: finance-industry annual pay

A sixth factor, finance_avg_annual_pay_2024, is BLS QCEW 2024 average annual pay in private finance and insurance workplaces (NAICS 52, private ownership 5, county aggregation 74). Higher is preferred. This is an industry average across jobs and seniority levels, not an entry-level finance occupation salary. Confidentiality-suppressed values stay missing. The current complete-case universe is 1,334 counties. Historical five-factor counts above describe the previous release.

For a full local rebuild, run the base preparation, then preparation_village.py, then preparation_finance.py, all with --project-root PATH. FINANCE_PAY_NOTES.md records the source, filtering, suppression, join counts and caveats. Broad all-industry pay was explored locally but is not an app factor.

## Background music update

The current village radio uses a 1:54 original instrumental arrangement of the public-domain Silent Night melody, generated with bells, soft chords and arpeggios. It loops and requests autoplay; browsers may require a play click to enable sound. The sidebar mute switch removes/stops the player, and turning it off restarts playback. Native audio controls provide pause, volume and mute. The former short Jingle Bells clip is no longer used. See assets/MUSIC_CREDITS.md.

## Final requirements audit

See FINAL_AUDIT.md for the requirement-by-requirement checks. NOAA’s special D.C. code is resolved with its official county correspondence table; the current six-factor ranking universe is 1,334 counties. The methodology tab is explicitly named How this works. Nothing has been submitted to Blackboard.
