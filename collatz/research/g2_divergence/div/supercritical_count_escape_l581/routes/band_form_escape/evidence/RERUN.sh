#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p output
python3 probe.py \
    --word-length 14 \
    --W-max 2 \
    --periodic-length 256 \
    --output output/results.json
