"""Diagnosis of the miss of the first series: the 50 points of each scatterplot of the authors' September 2017 draft (printed page 14),
read from the positions of the marks in the PDF, against our windows. It estimates nothing that enters the results.
Needs the PDF of the draft, which this repository does not hold: https://conference.nber.org/confer/2020/YSAIf20/EB1.pdf
(checksum in inputs/SOURCES.tsv). Needs PyMuPDF. Run after code/04_second_series.py.
Usage: python3 test/draft_figure_points.py <PDF of the September 2017 draft>
Writes out/draft_figure_points.csv (the points read from the figure; not kept in the repository), out/draft_figure_points.txt and
out/second_series_figure_distance.txt (the distance of the points of both labor productivity series to the plotted ones)."""
import sys
from pathlib import Path
if len(sys.argv) < 2 or not Path(sys.argv[1]).is_file():
    raise SystemExit("Missing: the PDF of the authors' September 2017 draft, not part of this repository. Get it at "
                     "https://conference.nber.org/confer/2020/YSAIf20/EB1.pdf and pass its path as the argument.")
import fitz
import numpy as np
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
from common import OUT, annual_second_series, windows
from importlib import import_module
ols = import_module("02_regress").ols

# plot area in points on the page (left, right, bottom, top), from the grid lines, and the axis ranges printed beside them
AXES = {"LP": ((209.2, 439.0, 214.9, 112.8), (1, 4, 0, 4)),
        "TFP": ((209.2, 439.2, 429.7, 309.8), (0, 3, 0, 3)),
        "TFPua": ((213.8, 433.4, 619.6, 524.9), (0, 2.5, 0, 2.5))}
page = fitz.open(sys.argv[1])[14]
marks = [page.get_image_rects(im[0]) for im in page.get_images()]
ours = pd.read_csv(OUT / "windows_main.csv")
rows, lines = [], []
for s, ((l, r, b, t), (x0, x1, y0, y1)) in AXES.items():
    m = [k for k in marks if all(t - 5 < (q.y0 + q.y1) / 2 < b + 5 for q in k)]
    assert len(m) == 1 and len(m[0]) == 50
    px = np.array([(q.x0 + q.x1) / 2 for q in m[0]]); py = np.array([(q.y0 + q.y1) / 2 for q in m[0]])
    x = x0 + (px - l) / (r - l) * (x1 - x0); y = y0 + (b - py) / (b - t) * (y1 - y0)
    o = ours[ours.series == s].sort_values("first_year")
    if abs(np.corrcoef(x, o.x_previous)[0, 1]) < abs(np.corrcoef(x[::-1], o.x_previous)[0, 1]):
        x, y = x[::-1], y[::-1]
    d = pd.DataFrame({"series": s, "first_year": o.first_year.values, "x_draft": x, "x_ours": o.x_previous.values,
                      "y_draft": y, "y_ours": o.y_next.values})
    rows.append(d)
    _, _, bb, _, r2 = ols(x, y)
    dx, dy = d.x_ours - d.x_draft, d.y_ours - d.y_draft
    lines.append(f"{s}: read from the figure: slope {bb[0]:.4f}, constant {bb[1]:.3f}, R2 {r2:.4f} | ours minus figure: "
                 f"x mean {dx.mean():+.4f}, largest {dx.abs().max():.4f}; y mean {dy.mean():+.4f}, largest {dy.abs().max():.4f}")
points = pd.concat(rows).round(4)
points.to_csv(OUT / "draft_figure_points.csv", index=False)
(OUT / "draft_figure_points.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))

# the same distances for the first series and for the second series (code/04_second_series.py)
w2 = windows(annual_second_series())
p = points[points.series == "LP"].merge(w2[w2.series == "LP"], on="first_year")
lines = ["Labor productivity, 50 points of the authors' September 2017 draft (printed page 14), distance in percentage points"]
for name, x, y in (("first series (dLP)", "x_ours", "y_ours"), ("second series (dY_prod - dhours)", "x_previous", "y_next")):
    dx, dy = (p[x] - p.x_draft).abs(), (p[y] - p.y_draft).abs()
    lines.append(f"{name}: x mean {dx.mean():.4f}, largest {dx.max():.4f}; y mean {dy.mean():.4f}, largest {dy.max():.4f}")
(OUT / "second_series_figure_distance.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
