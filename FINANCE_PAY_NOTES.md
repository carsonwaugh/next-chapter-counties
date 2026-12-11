# Finance-industry pay memo

## Source and pull date

BLS QCEW annual-average industry 52 CSV, 2024, downloaded December 11, 2026. Original URL: https://data.bls.gov/cew/data/api/2024/a/industry/52.csv. Raw hash, byte size and pull time are in the manifest. An all-industry file was also downloaded during exploration but is not used as an app factor.

## Rows and unit of observation

Raw finance file: 4,603 rows, 38 columns. Select private ownership 5, county sector aggregation 74, valid numeric county keys excluding 999 unallocated areas: 3,205 rows, one per county key.

## Period

2024 annual averages, all employees at private finance and insurance (NAICS 52) establishments.

## Missing and duplicates

Prepared keys are unique. Suppressed county pay rows: 551; all withheld pay stays missing. Nonpositive pay is not treated as a true zero. Complete six-factor app counties: 1,333.

## Cleaning

Keep raw avg_annual_pay and disclosure_code unchanged; create finance_avg_annual_pay_2024 as a numeric field with disclosure flags treated as missing. Do not impute from broad-pay, state or metro values. No raw bytes changed.

## Combining

Text county GEOID is unique on both sides, leading zeros preserved. Left join onto the 3,222-row county spine; expected and actual rows out 3,222. {"source": "finance industry pay", "spine_in": 3222, "source_in": 3205, "matched": 3202, "unmatched_spine": 20, "unmatched_source": 3, "spine_examples": [{"GEOID": "02013", "USPS": "AK", "NAME": "Aleutians East Borough"}, {"GEOID": "02158", "USPS": "AK", "NAME": "Kusilvak Census Area"}, {"GEOID": "06003", "USPS": "CA", "NAME": "Alpine County"}], "source_examples": ["78010", "78020", "78030"]}. Unmatched lists saved in output/finance_pay_unmatched_*.csv. Available joined pay values: 2,653; population control remains 340,110,988.

## Caveats

This is an industry measure, not an occupation or new-graduate salary. It covers all occupations and experience levels in private finance-and-insurance workplaces, includes wage components beyond base salary, and excludes finance occupations employed in other industries. Data are by job location, not employee residence. Average annual pay is total annual wages divided by annual-average employment, not the mean of surveyed job offers. Missing pay can reflect confidentiality suppression; it must not be scored as zero.
