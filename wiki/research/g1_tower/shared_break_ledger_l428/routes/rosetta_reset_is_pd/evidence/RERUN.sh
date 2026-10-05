#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p output
python3 probe.py \
    --seed-max 5000 \
    --step-cap 100000 \
    --output output/results.json
python3 join_probe.py \
    --seed-max 5000 \
    --step-cap 100000 \
    --output output/join_results.json >output/join_run.log 2>&1
cat output/join_run.log
