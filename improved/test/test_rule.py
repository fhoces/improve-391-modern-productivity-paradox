"""Can the comparison fail, and can it pass? It fails for the first series, passes for the second, and fails and passes on errors
put in on purpose (columns (2) and (3), which match, are used for the shifted windows)."""
import sys
from importlib import import_module
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
import pandas as pd
from common import OUT, annual_second_series, annual_sheet, windows
table = import_module("02_regress").table
c = import_module("03_compare")

real = pd.read_csv(OUT / "results_main.csv")
pick = lambda m, s: bool(m[(m.series == s) & (m.item == "coefficient")].within_4_percent.iloc[0])
assert not c.main_matches(c.compare(real)); print("rule fails for the first labor productivity series (dLP)")
second = c.compare(table(windows(annual_second_series())))
assert c.main_matches(second); print("rule passes for the second series (dY_prod - dhours)")
fixed = real.copy(); fixed.loc[(fixed.series == "LP") & (fixed.item == "coefficient"), "value"] = 0.0857
assert c.main_matches(c.compare(fixed)); print("rule passes when the printed value is put in")
fixed.loc[(fixed.series == "LP") & (fixed.item == "coefficient"), "value"] = -0.0857
assert not c.main_matches(c.compare(fixed)); print("rule fails on the opposite sign")
w = windows(annual_sheet())
assert pick(c.compare(real), "TFP") and pick(c.compare(real), "TFPua"); print("columns (2) and (3) pass as built")
gap = w.copy(); gap["y_next"] = gap.groupby("series").y_next.shift(-1); gap = gap.dropna()
m = c.compare(table(gap)); assert not pick(m, "TFP") and not pick(m, "TFPua"); print("later window one year too late: both fail")
swap = w.rename(columns={"x_previous": "y_next", "y_next": "x_previous"})
m = c.compare(table(swap)); print("windows swapped: TFP passes", pick(m, "TFP"), "| TFPua passes", pick(m, "TFPua"))
assert not (pick(m, "TFP") and pick(m, "TFPua"))
