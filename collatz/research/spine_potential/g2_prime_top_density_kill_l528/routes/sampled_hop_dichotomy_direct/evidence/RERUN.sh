#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 probe.py \
  --seed-max 5000 \
  --step-cap 100000 \
  --V-max 3 \
  --output results.json
python3 adaptive_probe.py \
  --seed-max 5000 \
  --step-cap 100000 \
  --V-max 3 \
  --local-n-max 200 \
  --output adaptive_results.json > adaptive_run.log 2>&1
cat adaptive_run.log
