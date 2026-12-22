#!/bin/sh
# Runs the whole chain. PY: a Python with pandas, numpy and xlrd.
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
sh code/00_get_data.sh
"$PY" code/01_windows.py
"$PY" code/02_regress.py
"$PY" code/03_compare.py
"$PY" code/04_second_series.py
