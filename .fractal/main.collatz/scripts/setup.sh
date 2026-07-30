#!/usr/bin/env bash
set -euo pipefail

# Environment setup -- runs at the start of every iteration
# ---------------------------------------------------------
#
# Must be idempotent. Update this script instead of installing
# packages inline, so the environment stays reproducible across
# iterations. The loop activates the repo venv automatically.

# L585 verify assets (math/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/assets/requirements.txt)
pip install -q "mpmath==1.3.0" "z3-solver==4.13.3.0"
