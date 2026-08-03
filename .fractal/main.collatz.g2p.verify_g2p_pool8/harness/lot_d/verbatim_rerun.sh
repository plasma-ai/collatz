#!/bin/sh
set -eu
ROOT="$(git rev-parse --show-toplevel)"
NODE="$ROOT/.fractal/main.collatz.g2p.verify_g2p_pool8"
SRC="$NODE/tmp/frozen_a2bc488a/math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/extended_levels/rs_class_aggregates.py"
RUN="$(mktemp -d "$NODE/tmp/lot_d_verbatim.XXXXXX")"
cp "$SRC" "$RUN/"
set +e
(cd "$RUN" && python3 rs_class_aggregates.py 10 12 14 16 18 20 22 24) > "$RUN/stdout.txt" 2>&1
rc=$?
set -e
cat "$RUN/stdout.txt"
[ "$rc" -eq 1 ]
grep -q "FileNotFoundError" "$RUN/stdout.txt"
grep -q "census/class_aggregates.json" "$RUN/stdout.txt"
printf '%s\n' "VERBATIM RERUN INSTRUCTION REFUTED return_code=$rc"
