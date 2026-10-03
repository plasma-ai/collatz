#!/bin/sh
# Planted-control mutations of a COPY of evidence/main.py (the extraction
# is never edited). Each mutation is applied with sed to a fresh copy under
# $W/mut_*.py, run, and its exit code recorded. Expectation per mutation
# is stated in the echo line.
#
# Filed form: the repository root is taken from this file's own location,
# the source is the card's evidence/main.py copied from the tree
# (byte-identical to the frozen evidence of 2026-09-18, checked on
# 2026-10-02), and the mutated copies go to $W, a scratch folder outside
# the repository (a fresh temporary directory unless W is set). The
# window_boundary mutation hangs by design; run this script under a
# timeout. BSD sed (`sed -i ''`), as the reviewer ran it.
set -u
ROOT=$(cd "$(dirname "$0")/../../../../../../.." && pwd)
W="${W:-$(mktemp -d)}"
mkdir -p "$W"
SRC="$W/main_frozen.py"
cp "$ROOT/collatz/theory/spine_potential/L26_schema_v1_reduction/evidence/main.py" "$SRC"

run() {
  name="$1"; expect="$2"; shift 2
  cp "$SRC" "$W/mut_$name.py"
  sed -i '' "$@" "$W/mut_$name.py"
  if cmp -s "$SRC" "$W/mut_$name.py"; then
    echo "mutation $name: SED DID NOT APPLY"; return
  fi
  out=$(python3 "$W/mut_$name.py" 2>&1); code=$?
  echo "mutation $name (expect $expect): exit=$code; last line: $(printf '%s\n' "$out" | tail -1)"
  printf '%s\n' "$out" | grep -i 'FAIL' | head -3 | sed 's/^/    /'
}

# (a) rho exponent off: use 2^{s_i} instead of 2^{s_{i-1}} in affine_data
run rho_offbyone "FAIL (B2 leg)" \
  -e 's/rho += a \*\* (L - 1 - i) \* b \* 2 \*\* s_partial$/rho += a ** (L - 1 - i) * b * 2 ** (s_partial + v)/'

# (b) determination boundary: v > d instead of v >= d in class_window
run window_boundary "FAIL (B1 leg)" \
  -e 's/        if v >= d:$/        if v > d:/'

# (c) drop +1 in the stall-guard LEG's local guard
run leg_guard_no_plus1 "FAIL (stall leg, when gmax\/gmin integral)" \
  -e 's/        guard = gmax \/\/ gmin + 1$/        guard = gmax \/\/ gmin/'

# (d) drop +1 in check_certificate's N** stall_guard (checker code path)
run checker_guard_no_plus1 "PASS = coverage gap (no leg exercises the accepted-certificate path)" \
  -e 's/    stall_guard = gmax \/\/ gmin + 1$/    stall_guard = gmax \/\/ gmin/'

# (e) floor instead of ceil in the threshold
run floor_threshold "FAIL (threshold exactness leg)" \
  -e 's/    threshold = max(1, ceil_div(bound.numerator, bound.denominator))$/    threshold = max(1, bound.numerator \/\/ bound.denominator)/'

# (f) drop the (C3) endpoint legibility check in check_class
run drop_c3_end "PASS = coverage gap (no leg feeds a class failing C3 alone)" \
  -e 's/    if d - s < tau:$/    if False:/'

# (g) sign error in the leading coefficient
run coeff_sign "FAIL (checker leg: all-ones must be rejected)" \
  -e 's/    coeff = q \* g_start \* 2 \*\* s - aL \* g_end$/    coeff = q * g_start * 2 ** s + aL * g_end/'
