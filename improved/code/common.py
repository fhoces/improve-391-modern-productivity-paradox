"""Paths and reading, shared by all scripts. TFP_FILE: the archived workbook (default inputs/quarterly_tfp.xls)."""
import os
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(os.environ.get("OUT_DIR", ROOT / "out"))
TFP_FILE = Path(os.environ.get("TFP_FILE", ROOT / "inputs" / "quarterly_tfp.xls"))
SERIES = {"LP": "dLP", "TFP": "dtfp", "TFPua": "dtfp_util"}   # our name: variable name in the workbook
FIRST, LAST = 1948, 2016


def raw_annual(path=TFP_FILE):
    """The sheet "annual" as the file gives it, one row per year."""
    d = pd.read_excel(path, sheet_name="annual", header=0)
    d = d[pd.to_numeric(d["date"], errors="coerce").notna()]
    return d.assign(year=d["date"].astype(int)).set_index("year")


def annual_sheet(path=TFP_FILE):
    """Annual growth rates as the file gives them (sheet "annual"), in percent."""
    d = raw_annual(path)
    return clean(d[list(SERIES.values())].rename(columns={v: k for k, v in SERIES.items()}))


def annual_second_series(path=TFP_FILE):
    """The second run: as annual_sheet, but labor productivity is the spending-side output less hours, dY_prod - dhours.
    The workbook's readme sheet gives this as the labor productivity the Bureau of Labor Statistics publishes."""
    d = annual_sheet(path)
    d["LP"] = clean(raw_annual(path)[["dY_prod", "dhours"]]).eval("dY_prod - dhours")
    return d


def annual_from_quarters(path=TFP_FILE):
    """The alternative: mean of the four annualized quarterly rates of each calendar year (sheet "quarterly")."""
    d = pd.read_excel(path, sheet_name="quarterly", header=1)
    d = d[d["date"].astype(str).str.fullmatch(r"\d{4}:Q[1-4]")]
    d = d.assign(year=d["date"].str[:4].astype(int))[["year"] + list(SERIES.values())]
    d = d[d["year"].between(FIRST, LAST)]
    assert (d.groupby("year").count() == 4).all().all(), "a year lacks a quarter"
    return clean(d.groupby("year").mean().rename(columns={v: k for k, v in SERIES.items()}))


def clean(d):
    d = d.loc[FIRST:LAST].astype(float)
    assert list(d.index) == list(range(FIRST, LAST + 1)) and d.notna().all().all(), "not 69 annual values"
    return d


def windows(d, length=10):
    """One row per first year t of the later window: y = mean of t..t+9, x = mean of t-10..t-1."""
    rows = []
    for t in range(FIRST + length, LAST - length + 2):
        for s in d.columns:
            rows.append((s, t, d.loc[t - length:t - 1, s].mean(), d.loc[t:t + length - 1, s].mean()))
    return pd.DataFrame(rows, columns=["series", "first_year", "x_previous", "y_next"])
