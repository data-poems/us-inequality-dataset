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

**Live visualization:** [https://datapoems.io/datavis/interactive/atlas/](https://datapoems.io/datavis/interactive/atlas/)

I collect inequality indicators for 3,222 US counties and county equivalents, alongside state veteran indicators and hospital facility records. The county tables cover food access proxies, healthcare proxies, housing, disability, income inequality, education, employment, and poverty.

I assembled this for the inequality visualization series at [dr.eamer.dev/datavis](https://dr.eamer.dev/datavis/). Census ACS and CMS are identified in the supplied metadata, and a USDA source workbook is included separately. Source documentation is incomplete for several derived indicators and veteran tables; see the limits below.

Part of the [Data Trove](https://dr.eamer.dev/datavis/data_trove/) collection.

---

## Corrections

**December 23, 2026.** Three files held wrong insurance and disability figures. If you downloaded them before this date, download them again.

| File | What was wrong | Now |
|------|----------------|-----|
| `healthcare/healthcare_desert_merged.csv` | `uninsured_pop` counted only boys under 6, so the median `uninsured_rate` was 0.12% | Everyone without coverage, from ACS table B27001. Median 8.23% |
| `disability/census_disability_by_county_2022.csv` | `disability_total`, `disability_rate`, `hearing_disability`, `vision_disability` and `independent_living_disability` added the wrong cells. `no_disability`, `one_disability` and `two_plus_disabilities` counted only people under 18 | Everyone in each table, from B18101 to B18103, B18107 and C18108. Median `disability_rate` 15.77%, was 1.07% |
| `merged/inequality_master.csv` | Both rates above, and the `healthcare_score`, `disability_score` and `composite_index` built on them | Rebuilt. The composite index moved 3.9 points on average and 21.4 at most |

Tied counties now share a rank in those two scores. Before, ties went by row order, which favored states early in the alphabet. I compared the ACS columns in the county tables with the Census files, and the others matched.

`rebuild_health_disability.py` in the [GitHub repository](https://github.com/data-poems/us-inequality-dataset) reproduces the corrected columns.

---

## What's Inside

### Food Deserts (`food_deserts/`)

| File | Records | Source |
|------|---------|--------|
| `food_desert_merged.csv` | 3,222 counties | Census ACS poverty and vehicle access; reference year unspecified |
| `state_rankings.json` | 52 state-level entries | Aggregated rankings, including DC and Puerto Rico |
| `worst_counties.json` | 10 counties | Counties ranked by a derived risk score |
| `children_impact.json` | 52 state-level entries | Estimated child poverty and vehicle access indicators |
| `snap_gap_states.json` | 20 states | Estimated SNAP coverage gaps |
| `regional_analysis.json` | -- | Regional breakdowns |
| `national_summary.json` | -- | National aggregate stats |

### Healthcare (`healthcare/`)

| File | Records | Source |
|------|---------|--------|
| `healthcare_desert_merged.csv` | 3,222 counties | Census ACS 2022 (B27001 insurance, B17001 poverty); no HRSA input |
| `cms_hospitals_2025.csv` | 5,421 hospitals | CMS Hospital Compare |

### Housing (`housing/`)

| File | Records | Source |
|------|---------|--------|
| `housing_crisis_merged.csv` | 3,222 counties | Census ACS 2022 (rent burden, income, units) |

### Veterans (`veterans/`)

| File | Records | Source |
|------|---------|--------|
| `military_firearm_merged_analysis.csv` | 54 records, 50 distinct states | Census ACS + CDC + VA; source URLs and reference years not supplied |
| `military_firearm_veterans.csv` | -- | Veteran population by state |
| `military_firearm_ptsd.csv` | -- | PTSD and mental health indicators |
| `military_firearm_suicide.csv` | -- | Veteran suicide rates |
| `military_firearm_va_healthcare.csv` | -- | VA healthcare enrollment |
| `military_firearm_firearms.csv` | -- | Firearm ownership rates |
| + 4 more CSVs with metadata | -- | Active duty, FFL, economic impact, spouse employment |

### Economic (`economic/`)

| File | Records | Source |
|------|---------|--------|
| `gini_by_county.csv` | 3,222 counties | Census ACS 2022 (B19083) |
| `unemployment_by_county.csv` | 3,222 counties | Census ACS 2022 (B23025) |
| `poverty_depth_by_county.csv` | 3,222 counties | Census ACS 2022 (C17002) |

### Education (`education/`)

| File | Records | Source |
|------|---------|--------|
| `education_by_county.csv` | 3,222 counties | Census ACS 2022 (B15003) |

### Disability (`disability/`)

| File | Records | Source |
|------|---------|--------|
| `census_disability_by_county_2022.csv` | 3,222 counties | Census ACS 2022 (B18101 to B18107, C18108) |

### CMS Hospitals (`cms/`)

| File | Records | Source |
|------|---------|--------|
| `cms_hospitals_20260121.csv` | 5,421 hospitals | CMS Hospital Compare; normalized column names |

### Source Data (`source/`)

| File | Size | Description |
|------|------|-------------|
| `food_access_atlas_2019.xlsx` | 82 MB | Raw USDA Food Access Research Atlas (Git LFS) |

---

## FIPS Codes

Every county-level file uses 5-digit FIPS codes as the primary key:

```
State FIPS (2 digits) + County FIPS (3 digits)
Example: "01001" = Autauga County, Alabama
```

County tables can be joined one-to-one on `fips`. Hospital tables use facility IDs (`facility_id` or `Facility ID`), and veteran tables use state names; neither joins directly on county FIPS. For example:

```python
import pandas as pd

food = pd.read_csv("food_deserts/food_desert_merged.csv", dtype={"fips": str})
health = pd.read_csv("healthcare/healthcare_desert_merged.csv", dtype={"fips": str})
housing = pd.read_csv("housing/housing_crisis_merged.csv", dtype={"fips": str})

merged = food.merge(health, on="fips", suffixes=("_food", "_health"), validate="one_to_one")
merged = merged.merge(housing, on="fips", validate="one_to_one")
```

---

## Quick Start

Run examples from the repository root. The fetch script uses only the Python standard library (Python 3.9+). The Python examples need pandas; `exploration.ipynb` needs pandas, NumPy, Matplotlib, and a Jupyter notebook environment. No dependency manifest or pinned versions are supplied.

To open the notebook in an environment with those packages installed:

```bash
jupyter notebook exploration.ipynb
```

The D3 example assumes D3 is available in the browser.

### Retrieve the source workbook

The CSV and JSON files can be used without the workbook. `source/food_access_atlas_2019.xlsx` is tracked with Git LFS, as configured in `.gitattributes`. With Git LFS installed, retrieve it from the repository root:

```bash
git lfs pull
```

This requires network access. A small text pointer in place of the workbook means the LFS object has not been downloaded.

### Refresh Census tables

```bash
python3 fetch_census_acs.py
```

This requires network access to the Census API and overwrites the Gini, unemployment, poverty-depth, and education CSVs and their metadata under this repository's `economic/` and `education/` directories. The script does not read `CENSUS_API_KEY`. It does not rebuild the master table or the other datasets.

### Rebuild the insurance and disability columns

```bash
python3 rebuild_health_disability.py
```

This needs pandas and network access, but no Census API key. It updates the insurance columns, the disability counts and the scores that use them.

### Python

```python
import pandas as pd

# Load any county-level dataset
df = pd.read_csv("food_deserts/food_desert_merged.csv", dtype={"fips": str})

# Counties with the highest poverty rates
worst = df.nlargest(20, "poverty_rate")
print(worst[["fips", "name", "poverty_rate", "no_vehicle_pct"]])
```

### D3.js

```javascript
const data = await d3.csv("healthcare/healthcare_desert_merged.csv");
// FIPS codes ready for choropleth mapping
```

---

## Data Sources

| Source | Agency | URL |
|--------|--------|-----|
| American Community Survey | Census Bureau | [data.census.gov](https://data.census.gov) |
| Food Access Research Atlas (separate source workbook) | USDA ERS | [ers.usda.gov](https://www.ers.usda.gov/data-products/food-access-research-atlas/) |
| Hospital Compare | CMS | [data.cms.gov](https://data.cms.gov/provider-data/dataset/xubh-q36u) |
| Health Professional Shortage Areas | HRSA | [data.hrsa.gov](https://data.hrsa.gov) |
| Veteran Statistics | VA + CDC | Multiple sources |

## Master Dataset

`merged/inequality_master.csv` has 3,222 rows with unique county FIPS keys. It combines county indicators and includes `composite_index` and six dimension scores: economic, education, healthcare, housing, food, and disability. Hospital facilities and state veteran records are separate tables.

The composite is a weighted average of the six scores: economic 25%, healthcare 20%, education, housing and food 15% each, disability 10%. `disability_score` is the county rank of `disability_rate`, from 0 to 100. `healthcare_score` is the mean of the ranks of `uninsured_rate` and `hospital_closure_risk`. The formulas for the other four scores are not supplied. Treat the scores as exploratory, and use the underlying indicators when you need a method you can reproduce.

## Provenance and Limits

- **Food access:** The county metadata identifies Census ACS poverty and vehicle access, without table IDs or a reference year. The workbook's presence does not establish that it contributed to the county CSV. No grocery-store fields support the earlier CBP claim. In every supplied county row, `snap_eligible_est = poverty_pop` and `snap_participants_est = round(snap_eligible_est * 0.67)`. This describes the stored values, not documented eligibility rules or measured SNAP enrollment. The assumption's rationale, vehicle-access denominators, and summary risk-score methods are not supplied.
- **Healthcare:** Uninsured rates are ACS survey estimates for everyone in table B27001, which leaves out people in institutions and on active duty. Counties under 50,000 people are marked rural. `hospital_closure_risk` contains no hospital data: it is 25 points for a population under 50,000 plus 25 points for a poverty rate of 20% or more. It is not a probability that a hospital closes. No HRSA shortage data is included.
- **Veterans:** The merged table has 54 records for 50 states. California appears three times, North Carolina twice, and Texas twice because installation-level economic impact records repeat state indicators. Do not sum repeated state populations or rates. The installation table lists Fort Liberty and Fort Bragg (Liberty) separately; their possible overlap is unresolved. The individual veteran-population table covers 49 states. Source URLs and reference years are missing across these files; creation timestamps do not establish reference years. The notebook retains installation repetitions in its veteran plots and summaries.
- **Hospitals:** Both snapshots contain the same 5,421 facility IDs and 38 columns. `healthcare/cms_hospitals_2025.csv` retains the CMS headers and zero-padded ZIP codes; `cms/cms_hospitals_20260121.csv` renames the first 11 columns, drops leading ZIP zeros in 356 rows, and writes five group-footnote fields with decimal suffixes in some rows. All other field values match by facility ID. The filenames alone do not establish different reporting periods. Preserve facility IDs as strings and pad ZIP codes to five digits when needed.
- **Coverage and missing values:** County files include DC and Puerto Rico and contain missing values. `food_deserts/state_rankings.json` and `food_deserts/children_impact.json` contain a nonstandard `NaN` for Puerto Rico's missing state name; strict JSON parsers reject those files. Source years vary; the fetch script covers only four ACS 2022 tables. The housing scatterplot uses complete rows across all three plotted fields so its coordinates and colors stay aligned.

---

## Related

- [Data Trove](https://dr.eamer.dev/datavis/data_trove/) -- full dataset catalog
- [lukesteuber.com](https://lukesteuber.com) -- portfolio
- [GitHub](https://github.com/data-poems/us-inequality-dataset)
- [HuggingFace Dataset](https://huggingface.co/datasets/lukeslp/us-inequality-atlas)
- [Kaggle Dataset](https://www.kaggle.com/datasets/lucassteuber/us-inequality-atlas)

---

## License

MIT. See [LICENSE](LICENSE).

Census, CMS, and USDA source material is third-party US federal data. Veteran source attribution and terms are not established by the supplied metadata; the MIT license does not resolve those missing source terms.
