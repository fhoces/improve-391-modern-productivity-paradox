# Artificial Intelligence and the Modern Productivity Paradox: Table 1.1 rebuilt from public data

Erik Brynjolfsson, Daniel Rock and Chad Syverson, "Artificial Intelligence and the Modern Productivity Paradox: A Clash of
Expectations and Statistics", in *The Economics of Artificial Intelligence: An Agenda*, 2019, https://www.nber.org/chapters/c14007.
The authors published no code or data. This folder holds Python code, written from the chapter, for Tables 1.1, 1.2 and 1A.1.
The first labor productivity series tried misses the main number (0.0586 against the printed 0.0857). The second series, tried after
that miss, gives 0.0857 and every number of Table 1.1. The project lead ruled that the second counts, with the mark "series chosen
after a first miss". The full account is in [../IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

## Input
One workbook, `quarterly_tfp.xls`, by John Fernald at the San Francisco Fed, in the copy the Internet Archive took on 28 July
2017. `code/00_get_data.sh` downloads it and checks it. Addresses and checksums are in `inputs/SOURCES.tsv`.

## Scripts
| Script | Gives |
|---|---|
| `code/00_get_data.sh` | the workbook, with its checksum tested |
| `code/01_windows.py` | the 50 pairs of adjacent ten-year averages, for three series |
| `code/02_regress.py` | the regressions and all standard errors (first labor productivity series) |
| `code/03_compare.py` | our numbers against the 54 printed ones, which are listed in the script |
| `code/04_second_series.py` | the second labor productivity series, beside the first, in `out/second_series.tsv` |
| `code/common.py` | paths and reading |

## How to run
    sh run_all.sh
    Rscript test/second_route.R inputs/quarterly_tfp.xls out
    python3 test/test_rule.py
    python3 test/draft_figure_points.py <PDF of the September 2017 draft>

The last command needs the PDF of the authors' September 2017 draft, which is not in this repository
(https://conference.nber.org/confer/2020/YSAIf20/EB1.pdf). It stops with that message when the PDF is not given.

`main` in a file name is the main specification (annual sheet of the workbook). `alternative` is the one fixed in advance
(annual values made from the quarterly sheet). It is reported beside the main one and never replaces it. Both were run with the
first labor productivity series only. `second_series` is the series tried after the first miss.
