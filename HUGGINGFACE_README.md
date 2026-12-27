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

I collect inequality indicators for 3,222 US counties and county equivalents, alongside CMS hospital facilities. Source years vary, and several derived indicators have incomplete provenance.

- **Repository:** [github.com/data-poems/us-inequality-dataset](https://github.com/data-poems/us-inequality-dataset)
- **Part of:** [Data Trove](https://dr.eamer.dev/datavis/data_trove/)

## Corrections

**December 27, 2026.** The Census Bureau publishes no median rent for ten sparsely populated counties, and the housing and master files treated the gap as a real figure. Loving County, Texas had a rent-to-income ratio of 1,200% and read "Extremely Burdened". The other nine read "Affordable".

| File | Now |
|------|-----|
| `housing/housing_crisis_merged.csv` | `rent_to_income_ratio` and `affordability_category` are empty for all ten |
| `merged/inequality_master.csv` | `rent_to_income_ratio` is empty for Loving County, and `housing_score` and `composite_index` are recalculated. Loving County's housing score goes from 50.1 to 0.2, and its composite from 51.0 to 43.5. No other county moves by more than 0.1 |

The ten are Alpine County, California; Owsley County, Kentucky; Cameron Parish, Louisiana; Borden, Glasscock, Kenedy, King, Loving and Terrell counties, Texas; and Daggett County, Utah.

**December 23, 2026.** Three files held wrong insurance and disability figures. If you downloaded them before this date, download them again.

| File | What was wrong | Now |
|------|----------------|-----|
| `healthcare/healthcare_desert_merged.csv` | `uninsured_pop` counted only boys under 6, so the median `uninsured_rate` was 0.12% | Everyone without coverage, from ACS table B27001. Median 8.23% |
| `disability/census_disability_by_county_2022.csv` | `disability_total`, `disability_rate`, `hearing_disability`, `vision_disability` and `independent_living_disability` added the wrong cells. `no_disability`, `one_disability` and `two_plus_disabilities` counted only people under 18 | Everyone in each table, from B18101 to B18103, B18107 and C18108. Median `disability_rate` 15.77%, was 1.07% |
| `merged/inequality_master.csv` | Both rates above, and the `healthcare_score`, `disability_score` and `composite_index` built on them | Rebuilt. The composite index moved 3.9 points on average and 21.4 at most |

Tied counties now share a rank in those two scores. Before, ties went by row order, which favored states early in the alphabet. I compared the ACS columns in the county tables with the Census files, and the others matched.

I also removed the `veterans/` folder, ten state tables on veterans, active duty, firearms, PTSD and suicide. Their veteran and total population counts were random numbers, not Census counts. The suicide rates matched no published VA figures, and none of the tables linked a source. Do not use copies from earlier downloads. No county file used them.

`rebuild_health_disability.py` in the [GitHub repository](https://github.com/data-poems/us-inequality-dataset) reproduces the corrected columns.

## Categories

| Category | Key File | Records | Source |
|----------|----------|---------|--------|
| Food Deserts | `food_deserts/food_desert_merged.csv` | 3,222 | Census ACS; year unspecified |
| Healthcare | `healthcare/healthcare_desert_merged.csv` | 3,222 | Census ACS 2022 (B27001, B17001) |
| Housing | `housing/housing_crisis_merged.csv` | 3,222 | Census ACS 2022 |
| Hospitals | `cms/cms_hospitals_20260121.csv` | 5,421 | CMS Hospital Compare |
| Economic (Gini) | `economic/gini_by_county.csv` | 3,222 | Census ACS 2022 (B19083) |
| Economic (Unemployment) | `economic/unemployment_by_county.csv` | 3,222 | Census ACS 2022 (B23025) |
| Economic (Poverty Depth) | `economic/poverty_depth_by_county.csv` | 3,222 | Census ACS 2022 (C17002) |
| Education | `education/education_by_county.csv` | 3,222 | Census ACS 2022 (B15003) |
| Disability | `disability/census_disability_by_county_2022.csv` | 3,222 | Census ACS 2022 (B18101 to B18107, C18108) |

## FIPS Code Convention

County tables use 5-digit FIPS codes (`state_fips + county_fips`): `"01001"` = Autauga County, Alabama. Hospital tables use facility IDs. Read county FIPS and facility IDs as strings.

## Sources

- [Census ACS](https://data.census.gov) (public domain)
- Separate source workbook: [USDA Food Access Atlas](https://www.ers.usda.gov/data-products/food-access-research-atlas/)
- [CMS Hospital Compare](https://data.cms.gov)
- [HRSA HPSA](https://data.hrsa.gov)

## Use and Limits

See [README.md](README.md) for Python examples, dependencies, notebook and fetch commands, Git LFS retrieval, and provenance limits. The fetch script uses the Python standard library and does not read `CENSUS_API_KEY`; it refreshes only the economic and education tables.

`merged/inequality_master.csv` contains 3,222 unique county rows, underlying indicators, a composite index, and six dimension scores. The composite is a weighted average of the six scores: economic 25%, healthcare 20%, education, housing and food 15% each, disability 10%. `disability_score` is the county rank of `disability_rate`, from 0 to 100. `healthcare_score` is the mean of the ranks of `uninsured_rate` and `hospital_closure_risk`. `housing_score` is the mean of the ranks of `pct_rent_burdened_30` and `rent_to_income_ratio`. For the ten counties with no rent figure it rests on the first alone. The formulas for the other three scores are not supplied.

Food metadata does not establish USDA input to the county table. The stored SNAP estimates equal poverty population and 67% of that population (rounded), respectively; the assumption's rationale is unavailable. Counties under 50,000 people are marked rural. `hospital_closure_risk` contains no hospital data: it is 25 points for a population under 50,000 plus 25 points for a poverty rate of 20% or more. No HRSA shortage data is included. I treat these undocumented indicators as exploratory values.

The two 5,421-row hospital files share facility IDs. The `cms/` copy renames the first 11 columns, drops leading ZIP zeros in 356 rows, and formats some footnotes as decimal strings; all other values match by facility ID. The filenames do not establish separate reporting periods.

## License

MIT. See the repository's [LICENSE](LICENSE). Census, CMS, and USDA material is third-party US federal data.
