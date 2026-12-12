# Climate and recreation factor memo

## Source and pull date

NOAA county temperatures (December 7, 2026 vintage) and Census County Business Patterns 2023 county file, downloaded December 11, 2026. URLs, sizes, hashes and pull times are in the raw manifest. Source metadata/readme is also preserved. The README row count counts text lines; the crosswalk count excludes its prose and header.

## Rows and unit of observation

NOAA full raw county-year rows: 413,364. Selected decade: 31,420, aggregated to 3,142 counties. CBP county-industry rows: 1,100,961; sector 71 records selected: 2,496.

## Period

Climate: arithmetic monthly averages over 2015â€“2024, requiring ten observations for every calendar month. Recreation: 2023 establishments divided by 2024 resident population, times 10,000.

## Missing and duplicates

Prepared county keys are unique. NOAA missing sentinels <= -90 become missing only in parsed measures. Missing CBP sector records remain missing, not assumed zero. Complete five-factor counties: 1,349.

## Cleaning

Use NOAA's official county crosswalk wherever supplied, including the special D.C. code 18511 -> 11001; otherwise translate its two-digit state index using the documented state table and concatenate the original county suffix. Retain all original raw fields. Aggregate repeated county-year climate records to monthly averages. Filter CBP to sector 71---- (arts, entertainment and recreation) only, excluding other industry levels before joining; select published establishment counts. No raw files changed.

## Combining

County-data spine: 3,222 rows. Both prepared GEOID keys are unique text, preserving zeros. Left one-to-one joins expected and produced 3,222 rows each. [{"source": "climate", "spine_in": 3222, "source_in": 3142, "matched": 3134, "unmatched_spine": 88, "unmatched_source": 8, "spine_examples": [{"GEOID": "09110", "USPS": "CT", "NAME": "Capitol Planning Region"}, {"GEOID": "09120", "USPS": "CT", "NAME": "Greater Bridgeport Planning Region"}, {"GEOID": "09130", "USPS": "CT", "NAME": "Lower Connecticut River Valley Planning Region"}], "source_examples": ["09001", "09003", "09005"]}, {"source": "recreation", "spine_in": 3222, "source_in": 2496, "matched": 2496, "unmatched_spine": 726, "unmatched_source": 0, "spine_examples": [{"GEOID": "01027", "USPS": "AL", "NAME": "Clay County"}, {"GEOID": "01029", "USPS": "AL", "NAME": "Cleburne County"}, {"GEOID": "01035", "USPS": "AL", "NAME": "Conecuh County"}], "source_examples": []}]. Population total remains 340,110,988. Source and spine unmatched lists saved in output/village_* files.

## Caveats

Monthly averages do not measure snowfall, winter storm risk, daily extremes, humidity or the number of comfortable days. Climate fit counts months inside the visitor's chosen inclusive mean-temperature range. Recreation includes employer establishments in the broad sector, not every park, free public facility, restaurant or attraction; it does not measure quality. Geographic changes can leave records unmatched. The population denominator is one year later than the establishment count. The app retains the full spine but ranks complete five-factor counties.
