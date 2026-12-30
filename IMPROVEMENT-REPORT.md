# Improvement report: Artificial Intelligence and the Modern Productivity Paradox

| | |
|---|---|
| Study | Artificial Intelligence and the Modern Productivity Paradox: A Clash of Expectations and Statistics |
| Authors | Erik Brynjolfsson, Daniel Rock and Chad Syverson, 2019 |
| Version used | Chapter 1 of The Economics of Artificial Intelligence: An Agenda (University of Chicago Press), pages 23-57, https://www.nber.org/chapters/c14007 |
| Census score before | 2 of 6: method described in detail; no code or data published |
| Census score after | 6 of 6: our code runs from public data and gives the main number and every number of Table 1.1. Marks: "our code", "archived copy of 2017", "series chosen after a first miss". The project lead ruled on this score on 22 December 2026 (section 4) |
| Date | 22 December 2026 |
| Done by | Fable 5.2 (plan, 20 November 2026) and Claude Opus 5.6 (one agent for the code, checks and report, another for the second check and the second run), under the census project's improvement protocol |
| Cost | 3.22 dollars at API list prices: 1.84 for the code and its checks and 1.38 for the second check |

## 1. Summary
The authors published no code or data for Table 1.1, which asks whether US productivity growth in one decade predicts growth
in the next. This work adds code that builds the table from a public file of the San Francisco Fed, in a copy of July 2017.
The first labor productivity series tried misses the main number: the coefficient is 0.0586 against the printed 0.0857, while
the two other columns match at the printed digits. A second labor productivity series of the same workbook, the one the workbook
says the Bureau of Labor Statistics publishes, gives 0.0857 and every other number of Table 1.1. It was tried after the first
miss, and the chapter does not say which series it used. The project lead ruled that the score is 6 of 6, with the mark "series
chosen after a first miss", because the published series in the same 2017 file gives the main number and every number of Table 1.1.

## 2. What the authors published
The text, tables and figures. No code and no data file was found.

Searched on 18 and 19 November 2026: the NBER pages of the chapter and of working paper 24001, GitHub, Zenodo, OSF, Harvard
Dataverse and one web search. Searched on 22 December 2026, by script, one look per place:

| Place | Result |
|---|---|
| University of Chicago Press page of the book | opens; no supplement, data or code link |
| Erik Brynjolfsson's site (home page) | opens; the chapter is not named there, no data or code for it |
| Chad Syverson's research page | opens; the chapter is listed with its PDF only |
| Daniel Rock's Wharton page | opens; the chapter is listed with its PDF only |
| Daniel Rock's own site, danielianrock.com | not seen: the site's security certificate does not carry its name, and the check was not bypassed |
| NBER acknowledgment page of the chapter | refused the script (403) |
| Folder of the NBER conference that holds the 2017 draft | refused the script (403) |

Two more web searches found nothing. The three places that could not be seen stay open: a package there would change the score
as published.

## 3. What was improved
**The data step** (`code/00_get_data.sh`, `code/01_windows.py`). It fetches one workbook, by John Fernald, and reads three annual
series for 1948 to 2016: labor productivity, total factor productivity (TFP), and TFP adjusted for utilization. It then forms
50 pairs of ten-year averages, each decade with the decade before it.

**The regressions** (`code/02_regress.py`). Each ten-year average is regressed on the previous one. The standard errors are
those of Table 1.1, Table 1.2, Table 1A.1 and the September 2017 draft.

**The comparison** (`code/03_compare.py`). It sets the results beside 54 numbers printed in the chapter and in the draft.

**The second run** (`code/04_second_series.py`). It repeats the regressions with the other labor productivity series of the
workbook, spending-side output less hours. Only labor productivity changes.

## 4. How it was checked
One agent wrote the code and ran the checks. A second agent ran everything again in a separate copy with a fresh download, got
identical result files, compared the 54 printed numbers with the pages, and reread the passages on the data. It found no error in
the code. It corrected what this report said of the draft's data sentence, added a missing choice (C14) and ran the second series.
By the first agent's record, the choices, the match rule and the vintage were fixed before any data file was downloaded.

- **The rule** was the same sign and within 4 percent of 0.0857. **The first series missed it** (32 percent off). **The second
  series, chosen after that miss, meets it** (less than 0.01 percent off).
- **The ruling.** On 22 December 2026 the project lead ruled that the score is 6 of 6, with the mark "series chosen after a first
  miss". The reason: the published Bureau of Labor Statistics labor productivity series, which is in the same 2017 file, gives the
  main number and every number of Table 1.1. The chapter does not say which series it used.

Table 1.1 (book page 34), labor productivity, in the order the series were tried:

| | Published | First series tried (dLP) | Second series (dY_prod - dhours) |
|---|---|---|---|
| Coefficient | **0.0857** | **0.0586** | **0.0857** |
| Standard error of the coefficient (1 lag) | 0.177 | 0.179 | 0.177 |
| Constant | 1.949 | 2.018 | 1.949 |
| Standard error of the constant (1 lag) | 0.398 | 0.414 | 0.398 |
| R-squared | 0.009 | 0.004 | 0.009 |
| Observations | 50 | 50 | 50 |

The two TFP columns of Table 1.1 do not depend on the labor productivity series:

| Table 1.1, page 34 | TFP | Adjusted TFP |
|---|---|---|
| Coefficient, published | 0.136 | 0.158 |
| Coefficient, this work | 0.136 | 0.158 |
| Standard error (1 lag), published | 0.158 | 0.187 |
| Standard error (1 lag), this work | 0.158 | 0.187 |
| Constant, published | 0.911 | 0.910 |
| Constant, this work | 0.911 | 0.910 |
| R-squared, published | 0.023 | 0.030 |
| R-squared, this work | 0.023 | 0.030 |
| Observations, both | 50 | 50 |

- **What misses.** With the first series, 1 of 16 labor productivity numbers of Table 1.1, Table 1A.1 and the draft is equal at the
  printed digits (the count of observations) and 9 of 16 are within 4 percent. With the second series all 16 are equal at the
  printed digits. The 32 numbers of the two TFP columns in the same three tables are equal at the printed digits in both runs.
- **Table 1.2 (page 34) is not reproduced, in either run.** None of its 6 standard errors is equal. With the first series, none of
  the two labor productivity values is within 4 percent. With the second series both are. The two TFP columns have 3 of their 4
  values within 4 percent. The chapter does not say how it assigns windows to decades. One reading was tried, as planned.

| Labor productivity | Published | First series | Second series |
|---|---|---|---|
| Standard errors, Table 1.2: coefficient, constant | 0.284, 0.682 | 0.307, 0.764 | 0.293, 0.690 |
| Largest distance to the 50 plotted points of the draft: earlier decade, later decade | | 0.166, 0.167 | 0.002, 0.005 |

- **Where the miss of the first series comes from.** The September 2017 draft draws the 50 points of each regression (page 14),
  and their positions can be read from the PDF. For the two TFP series they equal ours to within 0.004 percentage points. For
  the first labor productivity series they differ by up to 0.17. A regression on the authors' own plotted points gives 0.085,
  close to the printed 0.0857. So the windows and the method are right, and the authors' labor productivity series is not the first one.
- **What was chosen after a miss.** The second series was tried after the first one missed. The workbook's notes describe it as
  output measured from the spending side less hours, and say it equals the labor productivity the Bureau of Labor Statistics
  publishes. It was run with the same years, windows and formulas. No other series was tried. The fit, not the text of the
  chapter, points to it (section 5).
- **The alternative fixed in advance** makes annual values from the quarterly sheet. It is further away: 0.0383, 0.121
  and 0.133 for the three coefficients. It was run only with the first series.
- **A second route agrees.** An R script with other packages reads the workbook again and gives the same 54 numbers as the first run.
- **The comparison can fail and can pass.** The printed value passes, the opposite sign fails. The first series fails and the second
  passes. With the later window moved by one year, or the two windows swapped, the TFP columns fail.
- **A run in a separate copy**, with a fresh download, gives identical result files. The second agent's run did too.

## 5. What it does not do
- It does not settle from the text which labor productivity series the authors used. The chapter only defines it as total output
  divided by labor hours (page 32). Its footnote 10 gives the address of Fernald's page, after a sentence that lists all three
  series. The September 2017 draft says that its data come from Fernald's TFP and utilization-adjusted TFP series
  (page 12), which does not name labor productivity. The November 2017 working paper drops that sentence. No figure or table note
  names a source, and there is no data appendix. The workbook's own labor productivity column, the first series, does not contradict
  these words, and they do not name it either. The second series is chosen by its fit to the printed numbers and to the draft's plotted points.
- It does not reproduce Table 1.2 with either series.
- It does not overturn the authors' reading. Here too the coefficient is far from significant (0.48 standard errors from zero with
  the second series, 0.33 with the first) and below 0.1, and the R-squared is close to zero.
- It is not an estimate of an effect of artificial intelligence. Table 1.1 is about past productivity growth only. The chapter's
  own figures on AI (self-driving cars, call centers) are short calculations and are not rebuilt.
- It does not redraw the figures. The points of the draft's scatterplots were compared as numbers.

## 6. Choices the paper does not state
All are in `improved/out/choices.tsv`. The ones that matter most:

- **The main number.** Table 1.1, column (1), confirmed by the project lead. The authors call no result their main one. The 4
  percent rule comes from the improvement plan.
- **The version of the data.** The series is revised often, and the archive holds six versions from January to December 2017.
  The one used is the last copy before 13 September 2017, the date inside the draft's PDF. The workbook says it was produced on 5 June 2017.
- **Which labor productivity.** Two series of the workbook were run. The first is its column `dLP`, named in the plan, whose
  output is the average of the spending and the income side. The second, spending-side output less hours, was added after the
  first one missed. This choice moves the main number, and the ruling of the project lead rests on the second.
- **Windows.** They overlap and move one year at a time. The chapter does not say so, but only this gives 50 observations.
- **Averages** are simple means of the annual growth rates.
- **Standard errors** follow Stata's formulas (Bartlett weights and a small-sample correction). The TFP columns confirm this.
- **Decades in Table 1.2** are calendar decades of the first year of the later window.
- **Today's version of the workbook** was fetched and opened, and never run.

## 7. How to get the data
The workbook is public and needs no sign-in:
http://web.archive.org/web/20170728025843id_/http://www.frbsf.org/economic-research/files/quarterly_tfp.xls. `run_all.sh` downloads it.
Its checksum is in `inputs/SOURCES.tsv`. Today's version on the San Francisco Fed site was fetched but not run, because another
version may not be tried after a miss. The reading of the draft's figure needs the PDF of the September 2017 draft,
https://conference.nber.org/confer/2020/YSAIf20/EB1.pdf. This repository holds no data file and no file of the authors.

## 8. How to run it
Python 3 with pandas, numpy and xlrd. Run with Python 3.11.11, pandas 2.2.3, numpy 1.26.4 and xlrd 2.0.1. The second route needs R
with readxl and sandwich (run with R 4.4.0, readxl 1.4.3 and sandwich 3.1.1). Reading the draft's figure needs PyMuPDF (1.27.2).

From the folder `improved/`:

```
sh run_all.sh
Rscript test/second_route.R inputs/quarterly_tfp.xls out
python3 test/test_rule.py
python3 test/draft_figure_points.py <PDF of the September 2017 draft>
```

The last command stops with a message if the PDF is not given.

## 9. Files
- improved/ (the files of this work): `README.md`; `run_all.sh`; `code/`, the scripts (the printed numbers used as targets are
  in `03_compare.py`); `out/`, the choices, the windows, the results, the comparisons and the two runs side by side
  (`second_series.tsv`); `test/`, the second route, the test of the rule and the reading of the draft's figure (its output is
  `out/draft_figure_points.txt` and `out/second_series_figure_distance.txt`); `inputs/SOURCES.tsv`, the list of files to download.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 6 of 6, does not change.
