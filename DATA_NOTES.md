# Initial three-factor preparation (historical)

The current five-factor app adds climate and recreation; see VILLAGE_DATA_NOTES.md for the current 1,348-county ranking universe.

# Capstone factor preparation

## Source and pull date

Education: County Health Rankings & Roadmaps 2025 annual release, downloaded December 11, 2026 from https://www.countyhealthrankings.org/sites/default/files/media/document/analytic_data2025_v3.csv. Original publisher: University of Wisconsin Population Health Institute. Measure: some post-secondary education among adults ages 25â€“44; underlying ACS 2019â€“2023 estimates. Employment: existing USDA ERS workbook, 2018 and 2023 employed residents. Rent: existing Zillow September 2026 snapshot.

## Rows and unit of observation

Education valid geographic records: 3204; county-only: 3152. Final spine: 3222 counties. Eligible complete-factor counties: 1358.

## Period

Education 2019â€“2023, employment change 2018â€“2023, rent September 2026.

## Missing and duplicates

New source geography keys and join keys are unique. Coverage: {'rent_2026_09': 1358, 'employment_growth_pct': 3210, 'education_pct': 3143}. Complete cases: 1358; excluded: 1864. Missing values remain missing, not zero.

## Cleaning

Remove the variable-label row, 3205 to 3204 records; then filter countycode != 000, 3204 to 3152. Convert education raw fraction to percent in a new column; original source retained. Employment growth is 100 times (2023/2018 - 1), with missing/zero baseline excluded. The original county_table.csv is preserved; extension is county_table_capstone.csv.

## Combining

Left joins on unique five-character text GEOID. Expected and actual rows: 3222 at each join. Reports: [{"source": "education", "spine_in": 3222, "source_in": 3152, "matched": 3144, "unmatched_spine": 78, "unmatched_source": 8, "spine_examples": [{"GEOID": "72001", "USPS": "PR", "NAME": "Adjuntas Municipio"}, {"GEOID": "72003", "USPS": "PR", "NAME": "Aguada Municipio"}, {"GEOID": "72005", "USPS": "PR", "NAME": "Aguadilla Municipio"}], "source_examples": [{"GEOID": "09001"}, {"GEOID": "09003"}, {"GEOID": "09005"}]}, {"source": "employment", "spine_in": 3222, "source_in": 3233, "matched": 3221, "unmatched_spine": 1, "unmatched_source": 12, "spine_examples": [{"GEOID": "15005", "USPS": "HI", "NAME": "Kalawao County"}], "source_examples": [{"GEOID": "02201"}, {"GEOID": "02232"}, {"GEOID": "02261"}]}]. Gazetteer coordinates align exactly with all original spine keys and were copied in original order for the map.

## Caveats

Education describes residents, not the availability or quality of local colleges. Employed residents measure general employment, not finance positions or vacancies. Different source periods are explicit. Missing rents select larger rental markets. Map positions are Census internal points, not exact centers or homes.
