#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 probe.py \
  --word-length 14 \
  --W-max 2 \
  --periodic-length 256 \
  --output results.json
