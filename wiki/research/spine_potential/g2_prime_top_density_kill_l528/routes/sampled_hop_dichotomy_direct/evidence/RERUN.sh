#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p output
python3 probe.py \
    --seed-max 5000 \
    --step-cap 100000 \
    --V-max 3 \
    --output output/results.json
python3 adaptive_probe.py \
    --seed-max 5000 \
    --step-cap 100000 \
    --V-max 3 \
    --local-n-max 200 \
    --output output/adaptive_results.json >output/adaptive_run.log 2>&1
cat output/adaptive_run.log
