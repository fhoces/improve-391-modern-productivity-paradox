#!/bin/sh
# Downloads the workbook of the San Francisco Fed as the Internet Archive kept it on 28 July 2017, and checks it.
set -e
cd "$(dirname "$0")/.."
F=inputs/quarterly_tfp.xls
[ -f "$F" ] || curl -sSL -o "$F" "http://web.archive.org/web/20170728025843id_/http://www.frbsf.org/economic-research/files/quarterly_tfp.xls"
echo "7d91e114f646f8207ba47c76a6d6573a311fd3e7e41397b155bf185d71f013d3  $F" | shasum -a 256 -c -
