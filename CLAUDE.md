# Repository Guide

This repository contains county inequality indicators, hospital facility records, and a USDA source workbook. See [README.md](README.md) for the file inventory, provenance limits, and merge conventions.

## Data Pipeline

From the repository root, with Python 3.9+:

```bash
python3 fetch_census_acs.py
```

The script uses the Python standard library and requires network access to the Census ACS 2022 5-Year API. It does not read `CENSUS_API_KEY`. It overwrites CSVs and metadata under the repository's `economic/` and `education/` directories for these tables:

- B19083: Gini coefficient
- B15003: educational attainment
- B23025: employment status
- C17002: poverty depth

`housing_score` and the rent ratio were corrected by hand on December 27, 2026: ten counties have no published median rent, so keep their ratio empty. `python3 rebuild_health_disability.py` (needs pandas) rebuilds the insurance and disability columns, the two scores that use them, and the composite index. The fetch script does not regenerate the master dataset or its scores. Review the diff before keeping a refresh; restore the affected files from version control to discard it.

## Data Use

County CSVs use unique five-digit `fips` strings. Hospital CSVs use facility identifiers. Read identifier columns as strings and check join cardinality before aggregating.

`exploration.ipynb` uses pandas, NumPy, Matplotlib, and a Jupyter environment. The raw workbook in `source/` uses Git LFS. The repository has no dependency manifest, test suite, or CI workflow.

## Distribution

- Repository: `data-poems/us-inequality-dataset`
- Existing Hugging Face location: `lukeslp/us-inequality-atlas`
- Existing Kaggle location: `lucassteuber/us-inequality-atlas`

The two dataset cards are retained as distribution copies. External distribution freshness is not established by the repository files.
