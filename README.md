# Improvement of "Artificial Intelligence and the Modern Productivity Paradox: A Clash of Expectations and Statistics" (Brynjolfsson, Rock and Syverson)

Chapter 1 of *The Economics of Artificial Intelligence: An Agenda*, University of Chicago Press, 2019 (NBER Working Paper 24001, 2017).

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from
the chapter by the census project, that builds Tables 1.1, 1.2 and 1A.1 from a public workbook of the San Francisco Fed, with checks and
a test of the match rule. The project lead ruled that the study scores 7 of 7 on the census scale, with the marks "our code", "archived
copy of 2017" and "series chosen after a first miss". Everything is in `improved/`. It holds none of the authors' materials and no input data.

## Where to get the original materials

- **The chapter**: https://www.nber.org/chapters/c14007. The working paper of November 2017 is at https://www.nber.org/papers/w24001.
- **The authors' files**: none. The authors published no code and no data for the chapter. Section 2 of the report lists the places searched.
- **The workbook** `quarterly_tfp.xls` by John Fernald, San Francisco Fed (public): the copy of the Internet Archive of 28 July 2017,
  http://web.archive.org/web/20170728025843id_/http://www.frbsf.org/economic-research/files/quarterly_tfp.xls. `improved/code/00_get_data.sh`
  downloads it into `improved/inputs/` and checks its checksum (in `improved/inputs/SOURCES.tsv`).
- **The September 2017 draft** (PDF, needed only by `improved/test/draft_figure_points.py`): https://conference.nber.org/confer/2020/YSAIf20/EB1.pdf.

## Running

Python 3 with pandas, numpy and xlrd. R with readxl and sandwich for the second route. PyMuPDF for the draft's figure. From `improved/`:

    sh run_all.sh                                            # downloads the workbook, builds the tables, compares both runs
    Rscript test/second_route.R inputs/quarterly_tfp.xls out
    python3 test/test_rule.py
    python3 test/draft_figure_points.py <PDF of the September 2017 draft>
