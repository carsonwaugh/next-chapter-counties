# Validation — December 11, 2026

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
