# Final capstone audit — December 11, 2026

Result: the implemented app meets the explicit functional and data requirements checked below. This is a technical and requirements review, not a guarantee of an instructor's grade. Nothing was submitted.

Website: https://home-for-the-holidays-counties.streamlit.app/
Repository: https://github.com/carsonwaugh/next-chapter-counties

## Assignment checklist

| Requirement | Result and evidence |
|---|---|
| Live Streamlit Community Cloud website | Pass. Existing deployment runs on Python 3.12. Anonymous HTTP requests to the app and its app frame return 200 without a login redirect. Final corrected release is checked in the browser after publication. |
| Public GitHub repository with app code and data | Pass. GitHub reports private=false, branch main. Derived county data and runtime assets are tracked. |
| At least three factors | Pass. Six: rent, employment growth, education, climate fit, recreation and finance-industry pay. |
| New source downloaded and joined by county code | Pass. Education, NOAA climate, CBP recreation and QCEW finance pay added to the original student county spine. Audit and unmatched counts are in the app and source notes. |
| Direction, source and date for each factor | Pass. How this works lists all six measures, source links, reference periods, pull dates and preferred direction. |
| Visitor input becomes weights; show weights | Pass. Six 0–10 sliders, five starter presets, normalized displayed weights and Apply/Unwrap form. All-zero input displays guidance without a ranking. |
| Ranked county table | Pass. Top 25 with fit score and raw factor values; full ranking download. Filters preserve national score universe. |
| Two-county comparison | Pass. Both counties can be selected; six raw values, rank/score where eligible, factor-score chart and monthly temperature chart. Missing counties and same-county selection tested. |
| Useful charts | Pass. Stacked score-contribution chart, comparison bars, temperature lines with preference band, scatter chart and eligible-county map. Factor names and units shown. |
| Section called How this works | Pass after correction. The tab and heading now explicitly use that name, with festive village-ledger wording retained. |
| Scoring matches methodology | Pass. Independently recalculated 8,004 factor scores and 1,334 unequal-weight fit scores from sorted raw values and average tie ranks. Tested ties, constants, single-county input and inclusive temperature bounds. |
| Missing-data caveats | Pass. Fixed complete-case universe; no missing-to-zero imputation. Confidential QCEW suppression and historical geography mismatches explained. |
| Text identifiers and correct NOAA mapping | Pass after D.C. correction. All 1,334 ranked and 3,222 source county keys retain five digits. Official NOAA crosswalk resolves special D.C. code 18511 → 11001. |
| Relative paths and runtime requirements | Pass. Files resolve relative to the app file, independent of laptop-specific paths. Runtime third-party imports are streamlit, pandas and plotly, all pinned in requirements.txt. |
| Keep private/raw material out of repo | Pass. No data_raw, notes, .venv, .env, secrets.toml or credentials directory is tracked. No tracked file exceeds the 100 MB limit. |
| Original work | App and SVG village were authored for this project on the student's county data; instructor demo source was not used. Similar factor concepts are permitted by the brief. |
| Work beyond minimum | Implemented custom village illustration/theme, moving sleigh, snow, twinkling lights, original instrumental soundtrack, music controls, map, presets, filters and downloads. Extra-credit award remains the instructor's judgment. |

## Data audit

The spine has 3,222 rows and 26 app-source columns. 1,334 counties have all six factors; 1,888 are excluded from ranking but remain in lookup/comparison. The original county_table.csv is preserved.

- Checked rent against the original joined county table.
- Checked education against the CHR raw fraction multiplied by 100.
- Checked employment growth against USDA 2018/2023 employed residents.
- Checked recreation against raw sector-71 establishment counts and 2024 population.
- Checked finance pay against private NAICS-52 QCEW records and disclosure flags.
- Checked monthly climate values against independent NOAA county-correspondence matches and decade means, including missing sentinels.
- Verified the raw manifest hashes and byte sizes for 8 app inputs.

Coverage (counties with a usable value): {"rent_2026_09": 1358, "employment_growth_pct": 3210, "education_pct": 3143, "climate_months": 3134, "recreation_per_10k": 2496, "finance_avg_annual_pay_2024": 2653}.

## Issues found and fixed

1. Methodology was named The village ledger; renamed the tab/heading to explicitly include How this works.
2. NOAA's special D.C. code was not captured by standard state-number conversion. Applied the official county crosswalk, adding D.C. and increasing the eligible universe from 1,333 to 1,334. Updated coverage and regression checks.
3. A degree-symbol encoding mismatch in the saved test script was fixed. It affected the saved test lookup, not the displayed temperature label or calculations.

## Verification limits and expected behavior

The app uses historical snapshots, not live market or weather conditions. Finance pay is an industry-wide workplace average, not a graduate starting salary. County data cannot describe every neighborhood or occupation. Music autoplay depends on browser policy and may require one play click. Unmute restarts the track. Mobile tables can scroll horizontally to expose all factors. The tests verify the current release; they cannot guarantee permanent third-party hosting availability or a grade.

## Submission status

No Blackboard submission made. Submit the public website URL and repository URL yourself when ready, and keep both public and available for grading.
