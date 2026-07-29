#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 probe.py \
  --seed-max 5000 \
  --step-cap 100000 \
  --output results.json
python3 join_probe.py \
  --seed-max 5000 \
  --step-cap 100000 \
  --output join_results.json > join_run.log 2>&1
cat join_run.log
