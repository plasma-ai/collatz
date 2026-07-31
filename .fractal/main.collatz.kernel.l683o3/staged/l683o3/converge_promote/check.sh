#!/usr/bin/env bash
# CONVERGE 89.1 runnable check for the promotion drafts beside this script.
#
# Reproduces, from a PURGED clone of the repository at HEAD, every claim the
# convergence record files: all three GT(6) target forms and the filed L683
# positive content, sorry-free with axioms exactly
# [propext, Classical.choice, Quot.sound].
#
# Usage:  bash check.sh <repo-root> [workdir]
# Exits 0 only if every declaration prints the trio and nothing else.

set -euo pipefail

repo="${1:?usage: check.sh <repo-root> [workdir]}"
work="${2:-$(mktemp -d)}"
here="$(cd "$(dirname "$0")" && pwd)"

mkdir -p "$work"
work="$(cd "$work" && pwd)"
olean="$work/olean"
mkdir -p "$olean"

echo "== custody =="
( cd "$repo/.fractal/main.collatz.kernel.l683/staged/l683" &&
  shasum -a 256 -c DIGESTS.sha256 )
printf '%s  %s\n' \
  "154a5c0e2ec8d450c7117bcc83b5dff9cc61f0168ec6b645c97f2a9a71c368bb" \
  "$repo/.fractal/main.collatz.kernel.l683o3/seed_material/L683QualitativeTarget.lean" |
  shasum -a 256 -c -
( cd "$here" && shasum -a 256 -c DIGESTS.sha256 )

echo "== fresh clone + build =="
rm -rf "$work/clone"
git clone -q --no-hardlinks "$repo" "$work/clone"
lean_dir="$work/clone/lean"
( cd "$lean_dir" && lake exe cache get && lake build )

echo "== stage sources =="
cp "$here"/O3dFundamental.lean "$here"/GT6CensusAssembly.lean \
   "$here"/ConvergeGT6Dyadic.lean "$here"/ConvergeFidelityProbe.lean \
   "$here"/ConvergeDyadicProbe.lean "$lean_dir/"
cp "$repo/.fractal/main.collatz.kernel.l683/staged/l683/L683CensusCore.lean" \
   "$lean_dir/"
cp "$repo/.fractal/main.collatz.kernel.l683o3/seed_material/L683QualitativeTarget.lean" \
   "$lean_dir/"

echo "== compile chain =="
cd "$lean_dir"
base="$(lake env printenv LEAN_PATH)"
run() { LEAN_PATH="$olean:$base" lake env lean "$@" 2>&1; }

run -o "$olean/O3dFundamental.olean"        O3dFundamental.lean        | tee "$work/1.log"
run -o "$olean/L683CensusCore.olean"        L683CensusCore.lean        | tee "$work/2.log"
run -o "$olean/L683QualitativeTarget.olean" L683QualitativeTarget.lean | tee "$work/3.log"
run -o "$olean/GT6CensusAssembly.olean"     GT6CensusAssembly.lean     | tee "$work/4.log"
run -o "$olean/ConvergeGT6Dyadic.olean"     ConvergeGT6Dyadic.lean     | tee "$work/5.log"
run ConvergeFidelityProbe.lean                                         | tee "$work/6.log"
run ConvergeDyadicProbe.lean                                           | tee "$work/7.log"

echo "== verdict =="
cat "$work"/[1-7].log > "$work/all.log"

# every printed axiom line must be exactly the trio (or a strict subset of it)
if grep -E "depends on axioms" "$work/all.log" |
     grep -vE "\[propext(, Classical\.choice)?, Quot\.sound\]$"; then
  echo "FAIL: a declaration depends on an axiom outside the permitted trio"
  exit 1
fi

# the seven load-bearing targets must each have printed a line
for d in o3d_dyadic_card_le o3d_gt6Census o3d_garciaTalFloor \
         cvg_gt6Dyadic cvg_gt6DyadicEventual cvg_gt6Census cvg_garciaTalFloor \
         converge_census_inline converge_floor_inline converge_dyadic_inline; do
  grep -q "'.*\.$d' depends on axioms" "$work/all.log" || {
    echo "FAIL: no axiom line printed for $d"; exit 1; }
done

if grep -qE "error" "$work/all.log"; then
  echo "FAIL: compiler error"
  exit 1
fi

echo "PASS: all targets compiled, axioms within [propext, Classical.choice, Quot.sound]"
