# Validation â€” December 11, 2026

- 3,222 unique text county keys retained in app data; 1,358 complete-factor counties.
- Independent three-county scoring case gives 100, 50, 0; reversing preferences reverses the order.
- All-zero weights are rejected without crashing the app.
- Initial app run, profile changes, rent filters with zero results and state filtering pass Streamlit AppTest.
- Browser review: desktop opening view, county comparison, scatter chart and map render.
- Existing county_table.csv was preserved; capstone extensions are in county_table_capstone.csv.
- New education source hash and pull timestamp were added to the local raw manifest.
- Education raw fraction conversion, employment-growth formula and Benton County spot check are recorded in data/metadata.json and DATA_NOTES.md.

Deployment verified on Streamlit Community Cloud, Python 3.12.16, December 11, 2026: https://home-for-the-holidays-counties.streamlit.app/ . Browser confirmed Christmas layout, 1,358-county ranking and two-county comparison loaded successfully.

Christmas redesign: automated scoring and interaction checks passed again; festive desktop layout inspected in browser.

## Five-factor village update — December 11, 2026

- 1,348 complete five-factor counties; all 3,222 source spine rows retained.
- Climate test: a preferred 50–70°F range selects the synthetic 60°F county; changing to 75–85°F selects the 80°F county. Missing monthly temperature excludes that county.
- Weighted contribution sums equal fit scores; scores remain in [0,100].
- AppTest: five sliders, zero weights, priority profiles, climate range changes, empty budget result, state filter, and a missing-data comparison pass.
- Browser: original full village scene, gift cards, night palette and five controls rendered successfully.
- Optional music is synthesized from a public-domain Jingle Bells melody; no external player or autoplay.

## Current six-factor update — December 11, 2026

Finance-industry pay added using private-sector NAICS 52 QCEW county records. 1,333 counties have all six factors. The same scoring, climate reversal, fixed-universe, zero-weight, profile, filter and missing-data comparison checks passed with six importance sliders. Source withholding is treated as missing, not zero. County spot checks: Benton AR $90,979 and Washington AR $87,005 annual average pay (2024).

## Current music behavior — December 11, 2026

Verified 114-second stereo WAV, finite samples and peak below clipping. AppTest confirms a player is present initially, mute removes it, and unmute restores it without app errors. Loop and autoplay requested; browser policy can require a user play click. The former nine-second Jingle Bells player is replaced. The recording is synthesized locally, not downloaded from a commercial recording.

## Final pre-submission audit

Independent raw-source checks and a separately calculated six-factor percentile/weighted ranking pass. Verified hashes and sizes for eight raw input datasets. Official NOAA crosswalk corrects D.C. 18511 to 11001; current complete-data counties: 1,334. Fixed a saved-test degree-label encoding issue. Extended checks cover all presets, ties, constant and single-county cases, inclusive climate boundaries, same-county and missing-data comparisons, mute/unmute, alternate chart colors and empty lookup. Anonymous HTTP checks passed for app shell and app frame; GitHub repository is public. Mobile 390px layout and sidebar tested; both downloads opened and their schemas/sorting verified. Final published-version checks follow deployment.
