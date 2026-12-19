"""Build US homeownership and vacancy rates per quarter, for the US and its four regions, from the US Census Bureau
Current Population Survey/Housing Vacancy Survey (CPS/HVS) historical tables:
  histtab14.xlsx  homeownership rates, US and regions, from 1964 (one block per year, regions as rows, quarters as columns)
  histtab1.xlsx   rental vacancy rates, from 1956 (one block per year, quarters as rows, areas as columns)
  histtab2.xlsx   homeowner vacancy rates, from 1956 (same layout as table 1)
Year labels carry footnote digits ("19563" is 1956, note 3) or revision markers ("1979r1"); where Census prints a
year twice, the later (revised) block is kept. Values marked "*" (fourth quarter 2025, when October was not
surveyed) are kept and flagged. Writes data/us-homeownership-rate.csv. Needs openpyxl. Run: python3 scripts/build.py
"""
import csv
import io
import re
import urllib.request
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://www.census.gov/housing/hvs/data/"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
REGIONS = ["United States", "Northeast", "Midwest", "South", "West"]
QUARTERS = {"1st": 1, "2nd": 2, "3rd": 3, "4th": 4}
YEAR = re.compile(r"^(\d{4})(?:\d{1,2}|r\d)?$")


def sheet(name):
    req = urllib.request.Request(BASE + name, headers={"User-Agent": UA})
    wb = openpyxl.load_workbook(io.BytesIO(urllib.request.urlopen(req, timeout=120).read()), read_only=True, data_only=True)
    return list(wb.worksheets[0].iter_rows(values_only=True))


def year_of(cell):
    m = YEAR.match(str(cell).strip()) if cell is not None else None
    return int(m.group(1)) if m and 1950 < int(m.group(1)) < 2100 else None


def value(v, flags, key):
    if v is None or (isinstance(v, str) and v.strip() in ("", "NA")):
        return ""
    if isinstance(v, str):
        v = v.strip()
        if v.startswith("*"):
            flags.add(key)
            v = v[1:]
        v = float(v)
    return f"{v:g}"


def label(cell):
    return re.sub(r"[.…\s\d]+$", "", str(cell)).strip()


def main():
    data, partial = {}, set()
    year = None
    for r in sheet("histtab14.xlsx"):
        y = year_of(r[0])
        if y:
            year = y
            continue
        if year and r[0] and label(r[0]) in REGIONS:
            for q in range(1, 5):
                v = value(r[q], partial, (year, q))
                if v:
                    data.setdefault((year, q, label(r[0])), {})["homeownership_rate"] = v
    for name, col in (("histtab1.xlsx", "rental_vacancy_rate"), ("histtab2.xlsx", "homeowner_vacancy_rate")):
        rows = sheet(name)
        head = [label(h) if h else "" for h in rows[3]]
        idx = {reg: head.index(reg) for reg in REGIONS}
        year = None
        for r in rows[4:]:
            y = year_of(r[0])
            if y:
                year = y
                continue
            q = QUARTERS.get(re.sub(r"[.…\s]+$", "", str(r[0] or "")).strip()[:3])
            if year and q:
                for reg, i in idx.items():
                    v = value(r[i], partial, (year, q))
                    if v:
                        data.setdefault((year, q, reg), {})[col] = v
    keys = sorted(data, key=lambda k: (k[0], k[1], REGIONS.index(k[2])))
    assert keys[0][:2] == (1956, 1) and any(k[0] == 1964 and "homeownership_rate" in data[k] for k in keys)
    with open(ROOT / "data" / "us-homeownership-rate.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["quarter", "region", "homeownership_rate", "rental_vacancy_rate", "homeowner_vacancy_rate", "partial_quarter"])
        for k in keys:
            d = data[k]
            w.writerow([f"{k[0]}-Q{k[1]}", k[2], d.get("homeownership_rate", ""), d.get("rental_vacancy_rate", ""),
                        d.get("homeowner_vacancy_rate", ""), "true" if k[:2] in partial else ""])
    print(f"{len(keys)} rows, {keys[0][0]}..{keys[-1][0]}")


if __name__ == "__main__":
    main()
