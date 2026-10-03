#!/bin/sh
# Planted-control attack on the author harness: copy main.py into a
# work folder, apply one mutation at a time, run with the frozen
# tools/ on PYTHONPATH, and report the exit code. A mutation that
# the harness does NOT catch is reported as 'UNCAUGHT'.
# Filed form: the repository root is found from this file's location,
# the frozen main.py is the committed evidence/main.py, copied from the
# tree (byte-identical on 2026-10-02 to its text of 2026-09-18, the
# subject date), and the work folder is a fresh temporary directory.
# Run with sh from inside a clone; the interpreter must import the
# repository's tools.
set -u
ROOT=$(cd "$(dirname "$0")/../../../../../../.." && pwd)
WORK=$(mktemp -d)
TOOLS="$ROOT"
SRC="$WORK/frozen_main.py"
cp "$ROOT/collatz/theory/models_computation/L21_fixed_level_obstruction/evidence/main.py" "$SRC"
mkdir -p "$WORK"
echo "work folder: $WORK"

run_mutant() {
  name="$1"; pattern="$2"; replacement="$3"
  dir="$WORK/$name"; mkdir -p "$dir"
  python3 - "$SRC" "$dir/main.py" "$pattern" "$replacement" <<'EOF'
import sys
src, dst, pat, rep = sys.argv[1:5]
text = open(src).read()
count = text.count(pat)
if count != 1:
    print(f"    pattern occurrences = {count} (expected 1) for {pat!r}")
    sys.exit(2)
open(dst, 'w').write(text.replace(pat, rep))
EOF
  if [ $? -ne 0 ]; then echo "  [$name] PATTERN ERROR"; return; fi
  out=$(cd "$dir" && PYTHONPATH="$TOOLS" python3 main.py 2>&1); code=$?
  fails=$(printf '%s\n' "$out" | grep -c '\[FAIL\]')
  if [ "$code" -eq 0 ]; then verdict="UNCAUGHT (exit 0)"; else verdict="caught (exit $code, $fails FAIL lines)"; fi
  echo "  [$name] $verdict"
  printf '%s\n' "$out" | grep '\[FAIL\]' | sed 's/^/      /'
}

echo "Control: unmodified copy"
mkdir -p "$WORK/control"; cp "$SRC" "$WORK/control/main.py"
(cd "$WORK/control" && PYTHONPATH="$TOOLS" python3 main.py >/dev/null 2>&1); echo "  [control] exit $?"

# M1: wrong anchor value
run_mutant m1_anchor_off_by_one "N3_ANCHORS = {20: (27328, 2606201)" "N3_ANCHORS = {20: (27329, 2606201)"
# M2: wrong truncation digits
run_mutant m2_truncation_digits "40: (6402835000, 582334)}" "40: (6402835000, 582335)}"
# M3: survival test non-strict (undetectable mathematically for j >= 1; expect UNCAUGHT, harmless)
run_mutant m3_nonstrict_survival "survives = multiplier ** a2 > 2 ** (j - level_shift)" "survives = multiplier ** a2 >= 2 ** (j - level_shift)"
# M4: survival test at the child level +1 (off-by-one the other way)
run_mutant m4_child_plus_one "survives = multiplier ** a2 > 2 ** (j - level_shift)" "survives = multiplier ** a2 > 2 ** (j + 1 - level_shift)"
# M5: threshold floor(rho/d) instead of floor(rho/d)+1
run_mutant m5_threshold_minus_one "threshold = rho // d + 1" "threshold = rho // d"
# M6: threshold ceil-style floor(rho/d)+2
run_mutant m6_threshold_plus_one "threshold = rho // d + 1" "threshold = rho // d + 2"
# M7: DFS rho recurrence wrong (3*rho + 2^(j+1))
run_mutant m7_rho_recurrence "a2, rho2 = a + 1, 3 * rho + 2 ** j" "a2, rho2 = a + 1, 3 * rho + 2 ** (j + 1)"
# M8: Beatty set shifted in the check itself
run_mutant m8_beatty_check "beatty = {(3 ** a).bit_length() for a in range(kmax + 1)}" "beatty = {(3 ** a).bit_length() + 1 for a in range(kmax + 1)}"
# M9: DFS survival test uses parent level (should desync census)
run_mutant m9_dfs_parent_level "if 3 ** a2 > 2 ** (j + 1):" "if 3 ** a2 > 2 ** j:"
# M10: append-1 dip counted as realized dip instead (tests the append1 leg)
run_mutant m10_skip_survival_on_append1 "                if survives:" "                if survives or bit == 1:"
