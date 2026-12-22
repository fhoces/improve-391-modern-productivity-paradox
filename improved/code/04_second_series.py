"""Second run of the main specification, with the other labor productivity series of the same workbook: spending-side output less
hours, dY_prod - dhours (sheet "annual"). The workbook's readme sheet says that this is the labor productivity the Bureau of Labor
Statistics publishes. It was tried after the first series (dLP, run by 02_regress.py) missed the printed number. The project lead
ruled that it counts, with the mark "series chosen after a first miss". Same years, windows, regression and standard errors.
No other series was tried. Writes out/second_series.tsv: the two runs side by side.
Usage: python3 code/04_second_series.py"""
import sys
from importlib import import_module
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pandas as pd
from common import OUT, SERIES, annual_sheet, annual_second_series, raw_annual, windows
table = import_module("02_regress").table
compare = import_module("03_compare").compare

main = annual_sheet()
assert (raw_annual().loc[main.index, SERIES["LP"]].astype(float) == main.LP).all()      # same rows as the first run
w = windows(annual_second_series())
first = compare(pd.read_csv(OUT / "results_main.csv"))
second = compare(table(w))
keep = first.series != "LP"
assert (abs(first[keep].value.values - second[keep].value.values) < 1e-9).all()         # the two TFP columns do not move
a, b = first[~keep].reset_index(drop=True), second[~keep].reset_index(drop=True)
assert (a.item == b.item).all()
m = pd.DataFrame({"item": a.item, "where": a["where"], "first_series": a.value, "second_series": b.value,
                  "first_equal_at_printed_digits": a.equal_at_printed_digits, "second_equal_at_printed_digits": b.equal_at_printed_digits,
                  "first_within_4_percent": a.within_4_percent, "second_within_4_percent": b.within_4_percent})
m.round(6).to_csv(OUT / "second_series.tsv", sep="\t", index=False)
print(m.round(4).to_string(index=False))
t = b[b.item == "coefficient"].iloc[0]
print(f"second series: coefficient {t.value:.6f}, printed {t.printed}, {t.percent_off:+.2f} percent:",
      "MATCHES" if t.within_4_percent else "DOES NOT MATCH")
