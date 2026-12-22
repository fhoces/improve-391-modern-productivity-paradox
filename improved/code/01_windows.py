"""Annual growth 1948 to 2016 -> pairs of adjacent ten-year averages. Writes out/annual_*.csv and out/windows_*.csv."""
from common import OUT, annual_sheet, annual_from_quarters, windows

OUT.mkdir(exist_ok=True)
for name, d in (("main", annual_sheet()), ("alternative", annual_from_quarters())):
    w = windows(d)
    n = w.groupby("series").size()
    assert (n == 50).all(), n          # the printed number of observations
    d.to_csv(OUT / f"annual_{name}.csv")
    w.to_csv(OUT / f"windows_{name}.csv", index=False)
    print(name, "pairs per series:", n.to_dict(), "| later windows start", w.first_year.min(), "to", w.first_year.max(),
          "| mean of annual growth:", d.mean().round(3).to_dict())
