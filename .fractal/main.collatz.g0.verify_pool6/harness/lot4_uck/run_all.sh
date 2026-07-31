#!/bin/sh
set -eu
ROOT="${1:-.}"
PYTHONDONTWRITEBYTECODE=1 python3 \
  .fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/exact_audit.py \
  --root "$ROOT"
