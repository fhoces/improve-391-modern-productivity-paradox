"""Our numbers beside the numbers printed in the chapter and in the authors' September 2017 draft.
The rule: the labor productivity coefficient has the printed sign and is within 4 percent of the printed value."""
import pandas as pd
from common import OUT

BAND = 0.04
# The numbers printed in the paper, used as targets: (table, item) -> (labor productivity, TFP, adjusted TFP).
# Strings, so that the printed digits are kept.
PRINTED = {
    ("Table 1.1, book page 34", "coefficient"): ('0.0857', '0.136', '0.158'),
    ("Table 1.1, book page 34", "constant"): ('1.949', '0.911', '0.910'),
    ("Table 1.1, book page 34", "observations"): ('50', '50', '50'),
    ("Table 1.1, book page 34", "r_squared"): ('0.009', '0.023', '0.030'),
    ("Table 1.1, book page 34", "se_coefficient_newey_west_1"): ('0.177', '0.158', '0.187'),
    ("Table 1.1, book page 34", "se_constant_newey_west_1"): ('0.398', '0.188', '0.259'),
    ("Table 1.2, book page 34", "se_coefficient_cluster_decade"): ('0.284', '0.241', '0.362'),
    ("Table 1.2, book page 34", "se_constant_cluster_decade"): ('0.682', '0.310', '0.524'),
    ("Table 1A.1, book page 52", "se_coefficient_newey_west_2"): ('0.207', '0.181', '0.221'),
    ("Table 1A.1, book page 52", "se_constant_newey_west_2"): ('0.465', '0.216', '0.306'),
    ("Table 1A.1, book page 52", "se_coefficient_newey_west_3"): ('0.227', '0.197', '0.246'),
    ("Table 1A.1, book page 52", "se_constant_newey_west_3"): ('0.511', '0.233', '0.341'),
    ("Table 1A.1, book page 52", "se_coefficient_newey_west_4"): ('0.242', '0.208', '0.266'),
    ("Table 1A.1, book page 52", "se_constant_newey_west_4"): ('0.545', '0.244', '0.368'),
    ("Table 1A.1, book page 52", "se_coefficient_newey_west_10"): ('0.278', '0.233', '0.311'),
    ("Table 1A.1, book page 52", "se_constant_newey_west_10"): ('0.624', '0.257', '0.412'),
    ("September 2017 draft, regression table, printed page 13", "se_coefficient_robust"): ('0.132', '0.121', '0.137'),
    ("September 2017 draft, regression table, printed page 13", "se_constant_robust"): ('0.297', '0.145', '0.189'),
}
SERIES_ORDER = ("LP", "TFP", "TFPua")


def targets():
    return pd.DataFrame([(s, item, v[i], where) for (where, item), v in PRINTED.items()
                         for i, s in enumerate(SERIES_ORDER)], columns=["series", "item", "printed", "where"])


def compare(results):
    t = targets()
    m = t.merge(results, on=["series", "item"], how="left", validate="one_to_one")
    assert m.value.notna().all()
    p = m.printed.astype(float)
    dec = m.printed.str.split(".").str[1].fillna("").str.len()
    m["equal_at_printed_digits"] = [f"{v:.{d}f}" == s for v, d, s in zip(m.value, dec, m.printed)]
    m["percent_off"] = 100 * (m.value / p - 1)
    m["within_4_percent"] = (m.value * p > 0) & ((m.value - p).abs() <= BAND * p.abs())
    return m


def main_matches(m):
    return bool(m[(m.series == "LP") & (m.item == "coefficient")].within_4_percent.iloc[0])


COLUMNS = ["series", "item", "where", "value", "equal_at_printed_digits", "within_4_percent"]   # the printed numbers are not repeated

if __name__ == "__main__":
    for name in ("main", "alternative"):
        m = compare(pd.read_csv(OUT / f"results_{name}.csv"))
        m[COLUMNS].round(6).to_csv(OUT / f"comparison_{name}.tsv", sep="\t", index=False)
        r = m[(m.series == "LP") & (m.item == "coefficient")].iloc[0]
        print(f"{name}, first labor productivity series (dLP): coefficient {r.value:.6f}, printed {r.printed}, {r.percent_off:+.2f} percent:",
              "MATCHES" if main_matches(m) else "DOES NOT MATCH")
        print(m.groupby("where", sort=False)[["equal_at_printed_digits", "within_4_percent"]].agg(["sum", "size"]).to_string())
