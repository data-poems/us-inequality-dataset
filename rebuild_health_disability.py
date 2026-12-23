#!/usr/bin/env python3
"""Rebuild the insurance and disability columns from Census ACS 2018-2022 table files.

Updates, in place:
  healthcare/healthcare_desert_merged.csv              uninsured_pop, uninsured_rate
  disability/census_disability_by_county_2022.csv      every count except total_population
  merged/inequality_master.csv                         both rates, healthcare_score,
                                                       disability_score, composite_index

Needs pandas and network access. No Census API key. Pass a folder that already holds the
table files (b27001.dat and so on) to skip the downloads:
  python3 rebuild_health_disability.py [folder]
"""
import sys
import tempfile
import urllib.request
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
BASE = "https://www2.census.gov/programs-surveys/acs/summary_file/2022/table-based-SF/data/5YRData/"
CACHE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.mkdtemp())

WEIGHTS = {"economic_score": .25, "education_score": .15, "healthcare_score": .20,
           "housing_score": .15, "food_score": .15, "disability_score": .10}


def table(name):
    """County rows of one ACS table; returns a function that adds up numbered estimates."""
    path = CACHE / f"{name}.dat"
    if not path.exists():
        print("downloading", name)
        urllib.request.urlretrieve(f"{BASE}acsdt5y2022-{name}.dat", path)
    d = pd.read_csv(path, sep="|", dtype={"GEO_ID": str}, low_memory=False)
    d = d[d.GEO_ID.str.startswith("0500000US")]
    d.index = d.GEO_ID.str[-5:]
    return lambda *cells: d[[f"{name.upper()}_E{c:03d}" for c in cells]].astype(int).sum(axis=1)


def load(path):
    return pd.read_csv(ROOT / path, dtype=str, keep_default_na=False).set_index("fips")


def rank(s):
    """0 to 100 across counties; tied counties share the average rank."""
    return (s.rank(method="average") - 1) / (len(s) - 1) * 100


def put(frame, column, values, places=None):
    values = values.reindex(frame.index)
    assert values.notna().all(), column
    frame[column] = values.astype(int).astype(str) if places is None else values.round(places).astype(str)


# Age groups in each table: men first, then women. Tables 4 to 6 start at age 5, table 7 at 18.
ALL_AGES = (4, 7, 10, 13, 16, 19, 23, 26, 29, 32, 35, 38)
FROM_5 = (4, 7, 10, 13, 16, 20, 23, 26, 29, 32)
FROM_18 = (4, 7, 10, 13, 17, 20, 23, 26)

insurance, disability, kinds = table("b27001"), table("b18101"), table("c18108")
uninsured = insurance(*range(5, 30, 3), *range(33, 58, 3))
uninsured_rate = (uninsured / insurance(1) * 100).round(2)
disabled = disability(*ALL_AGES)
disability_rate = (disabled / disability(1) * 100).round(2)
one, two_plus, none = kinds(3, 7, 11), kinds(4, 8, 12), kinds(5, 9, 13)
assert (one + two_plus == disabled).all() and (disabled + none == disability(1)).all()

h = load("healthcare/healthcare_desert_merged.csv")
put(h, "uninsured_pop", uninsured)
put(h, "uninsured_rate", uninsured_rate, 2)

d = load("disability/census_disability_by_county_2022.csv")
put(d, "disability_total", disabled)
put(d, "disability_rate", disability_rate, 2)
put(d, "no_disability", none)
put(d, "one_disability", one)
put(d, "two_plus_disabilities", two_plus)
for column, name, cells in (("hearing_disability", "b18102", ALL_AGES), ("vision_disability", "b18103", ALL_AGES),
                            ("cognitive_disability", "b18104", FROM_5), ("ambulatory_disability", "b18105", FROM_5),
                            ("self_care_disability", "b18106", FROM_5), ("independent_living_disability", "b18107", FROM_18)):
    put(d, column, table(name)(*cells))

m = load("merged/inequality_master.csv")
put(m, "uninsured_rate", uninsured_rate, 2)
put(m, "disability_rate", disability_rate, 2)
put(m, "healthcare_score", (rank(m.uninsured_rate.astype(float)) + rank(m.hospital_closure_risk.astype(float))) / 2, 1)
put(m, "disability_score", rank(m.disability_rate.astype(float)), 1)
put(m, "composite_index", sum(m[c].astype(float) * w for c, w in WEIGHTS.items()), 1)

for frame, path in ((h, "healthcare/healthcare_desert_merged.csv"), (d, "disability/census_disability_by_county_2022.csv"),
                    (m, "merged/inequality_master.csv")):
    frame.reset_index().to_csv(ROOT / path, index=False, lineterminator="\n")
    print("wrote", path)
