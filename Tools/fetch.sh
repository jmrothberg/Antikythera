#!/bin/bash
set -eu
mkdir -p Evidence tmp
base=https://dataverse.harvard.edu/api
curl --fail --location "$base/datasets/:persistentId/?persistentId=doi:10.7910/DVN/UCXZWU" -o Evidence/raw.json
if [ ! -s tmp/tiff.zip ]; then curl --fail --location "$base/access/datafile/3227451" -o tmp/tiff.zip; fi
if [ ! -s tmp/raw.zip ]; then curl --fail --location "$base/access/datafile/3227541" -o tmp/raw.zip; fi
.venv/bin/python Tools/evidence.py
.venv/bin/python Tools/periods.py
