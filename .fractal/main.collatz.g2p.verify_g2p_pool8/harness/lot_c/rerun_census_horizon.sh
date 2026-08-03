#!/bin/sh
set -eu
ROOT="$(git rev-parse --show-toplevel)"
NODE="$ROOT/.fractal/main.collatz.g2p.verify_g2p_pool8"
SRC="$NODE/tmp/frozen_a2bc488a/math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/census_horizon"
OUT="$NODE/tmp/execute/author_rerun"
mkdir -p "$OUT"
cp "$SRC/main.py" "$SRC/exit_side_survival.py" "$OUT/"
python3 "$OUT/main.py" | tee "$OUT/main.stdout"
python3 "$OUT/exit_side_survival.py" | tee "$OUT/exit_side_survival.stdout"
python3 - "$OUT/main.stdout" "$OUT/exit_side_survival.stdout" <<'PY'
import pathlib, sys
main = pathlib.Path(sys.argv[1]).read_text()
survival = pathlib.Path(sys.argv[2]).read_text()
assert "CENSUS_HORIZON PASS checks=46 fails=0" in main
assert "NOTE ON SCOPE: this is a sampled rate MEASUREMENT" in survival
print("AUTHOR OUTPUT MARKERS PRESENT")
PY
