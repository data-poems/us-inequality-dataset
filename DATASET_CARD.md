---
license: mit
task_categories:
  - tabular-classification
  - feature-extraction
language:
  - en
tags:
  - inequality
  - food-deserts
  - healthcare
  - housing
  - veterans
  - disability
  - education
  - economics
  - gini-coefficient
  - census
  - fips
  - county-level
  - united-states
pretty_name: US Inequality Atlas
size_categories:
  - 1K<n<10K
---

# US Inequality Atlas

I collect inequality indicators for 3,222 US counties and county equivalents, alongside state veteran indicators and CMS hospital facilities. Source years vary, and several derived indicators have incomplete provenance.

- **Repository:** [github.com/data-poems/us-inequality-dataset](https://github.com/data-poems/us-inequality-dataset)
- **Part of:** [Data Trove](https://dr.eamer.dev/datavis/data_trove/)

## Categories

| Category | Key File | Records | Source |
|----------|----------|---------|--------|
| Food Deserts | `food_deserts/food_desert_merged.csv` | 3,222 | Census ACS; year unspecified |
| Healthcare | `healthcare/healthcare_desert_merged.csv` | 3,222 | Census ACS 2022 proxies |
| Housing | `housing/housing_crisis_merged.csv` | 3,222 | Census ACS 2022 |
| Hospitals | `cms/cms_hospitals_20260121.csv` | 5,421 | CMS Hospital Compare |
| Veterans | `veterans/military_firearm_merged_analysis.csv` | 54 records, 50 states | Census + CDC + VA; source URLs and years unavailable |
| Economic (Gini) | `economic/gini_by_county.csv` | 3,222 | Census ACS 2022 (B19083) |
| Economic (Unemployment) | `economic/unemployment_by_county.csv` | 3,222 | Census ACS 2022 (B23025) |
| Economic (Poverty Depth) | `economic/poverty_depth_by_county.csv` | 3,222 | Census ACS 2022 (C17002) |
| Education | `education/education_by_county.csv` | 3,222 | Census ACS 2022 (B15003) |
| Disability | `disability/census_disability_by_county_2022.csv` | 3,222 | Census ACS 2022 (S1810) |

## FIPS Code Convention

County tables use 5-digit FIPS codes (`state_fips + county_fips`): `"01001"` = Autauga County, Alabama. Hospital tables use facility IDs; veteran tables use state names. Read county FIPS and facility IDs as strings. The veteran merged table repeats state indicators for installation matches: California has three rows, North Carolina two, and Texas two. Do not sum those repeated state indicators.

## Sources

- [Census ACS](https://data.census.gov) (public domain)
- Separate source workbook: [USDA Food Access Atlas](https://www.ers.usda.gov/data-products/food-access-research-atlas/)
- [CMS Hospital Compare](https://data.cms.gov)
- [HRSA HPSA](https://data.hrsa.gov)

## Use and Limits

See [README.md](README.md) for Python examples, dependencies, notebook and fetch commands, Git LFS retrieval, and provenance limits. The fetch script uses the Python standard library and does not read `CENSUS_API_KEY`; it refreshes only the economic and education tables.

`merged/inequality_master.csv` contains 3,222 unique county rows, underlying indicators, a composite index, and six dimension scores. The score-generation code, weights, normalization, and missing-value policy are unavailable.

Food metadata does not establish USDA input to the county table. The stored SNAP estimates equal poverty population and 67% of that population (rounded), respectively; the assumption's rationale is unavailable. Healthcare metadata describes Census proxies rather than HRSA designations, without proxy or risk-score formulas. Veteran source URLs and reference years are unavailable. I treat these undocumented indicators as exploratory values.

The two 5,421-row hospital files share facility IDs. The `cms/` copy renames the first 11 columns, drops leading ZIP zeros in 356 rows, and formats some footnotes as decimal strings; all other values match by facility ID. The filenames do not establish separate reporting periods.

## License

MIT. See the repository's [LICENSE](LICENSE). Census, CMS, and USDA material is third-party US federal data. Veteran source terms are not established by the supplied metadata.
