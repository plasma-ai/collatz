#!/usr/bin/env bash
set -euo pipefail

# Fresh, path-scoped keeper re-run from the docket's committed bytes.
# Usage: bash .../keeper_rerun.sh L578|L579|L580

lot="${1:-}"
case "$lot" in
  L578) stem="L578_clearance_financing_cap" ;;
  L579) stem="L579_bounded_recycling_exclusion" ;;
  L580) stem="L580_bounded_bank_sunit_exclusion" ;;
  *) printf 'usage: %s L578|L579|L580\n' "$0" >&2; exit 64 ;;
esac

repo="$(git rev-parse --show-toplevel)"
node="$repo/.fractal/main.collatz.verify_g1_countersign"
docket="e6870cdc2986eeecde8f1314de3e7c2674313b85"
old_l580="a5e5451d0d6605183beb2ce10b43ca6afa5ae0de"
claim="math/g1_tower/$stem"
scratch="$node/tmp/keeper_rerun/$lot"
rm -rf "$scratch"
mkdir -p "$scratch/docket"
git archive "$docket" -- "$claim" | tar -x -C "$scratch/docket"
verify="$scratch/docket/$claim/evidence/verify"

case "$lot" in
  L578)
    output="/tmp/L578_verify_results.json"
    rm -f "$output"
    (
      cd "$verify"
      python3 main.py \
        --seed-limit 3000 \
        --hop-cap 20000 \
        --output "$output"
    ) | tee "$scratch/stdout.txt"
    ;;
  L579)
    # This literal path is serialized in the recorded JSON.
    output="/tmp/L579_verify_results.json"
    rm -f "$output"
    (
      cd "$verify"
      python3 main.py \
        --seed-limit 1500 \
        --hop-cap 20000 \
        --a-max 60 \
        --b-max 60 \
        --odd-max 15 \
        --carry-max 15 \
        --threshold-search-cap 1000 \
        --output "$output"
    ) | tee "$scratch/stdout.txt"
    ;;
  L580)
    output="/tmp/L580_verify_results.json"
    rm -f "$output"
    mkdir -p "$scratch/frozen"
    # The evidence README's whole-tree setup is narrowed to the sole path that
    # its citation-carriage walk actually reads, as the commission requires.
    git archive "$old_l580" -- "$claim" | tar -x -C "$scratch/frozen"
    (
      cd "$verify"
      python3 main.py \
        --d-max 3 \
        --g-max 3 \
        --endpoint-m-max 63 \
        --source-m-cap 1000000 \
        --bridge-w-max 3 \
        --saturation-hops 6 \
        --frozen-root "$scratch/frozen" \
        --output "$output"
    ) | tee "$scratch/stdout.txt"
    ;;
esac

cmp "$verify/results.json" "$output"
printf 'IDENTICAL fresh results.json == committed results.json\n'
shasum -a 256 "$verify/results.json" "$output"
