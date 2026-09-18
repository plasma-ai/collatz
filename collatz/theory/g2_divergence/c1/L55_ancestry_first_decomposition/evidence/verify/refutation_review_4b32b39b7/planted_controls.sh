#!/bin/sh
# Planted-control attack on the author's evidence: each mutation must make
# main.py exit nonzero. Mutated copies live in this work folder only; the
# extraction is never edited.
set -u
WORK=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$WORK/../../../../../../../.." && pwd)
SRC=$WORK/../../main.py
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$ROOT
mkdir -p "$WORK/mut"

run() {
  name=$1; file=$2
  out=$(python3 "$file" --quick 2>&1); code=$?
  echo "--- $name: exit $code"
  echo "$out" | grep -E 'FAIL|FAILURES|ALL CHECKS|Error' | sed 's/^/    /'
}

# M1: branching criterion 4 -> 2 on the charter map (the (b) criterion mutated)
sed 's/("C", c_plus, 1, 4),/("C", c_plus, 1, 2),/' "$SRC" > "$WORK/mut/m1.py"
grep -c '("C", c_plus, 1, 2),' "$WORK/mut/m1.py" >/dev/null || echo "M1 sed did not apply"
run "M1 charter branch class 4->2" "$WORK/mut/m1.py"

# M2: drop the +1 in the ray sum (identity off by the number of rays)
sed 's/floor_log2(x \/\/ m) + 1/floor_log2(x \/\/ m)/' "$SRC" > "$WORK/mut/m2.py"
grep -q 'floor_log2(x // m)$' "$WORK/mut/m2.py" || echo "M2 sed did not apply"
run "M2 ray sum without +1" "$WORK/mut/m2.py"

# M3: membership table classifies every cycle-detected orbit as a member
sed '/if m in seen:/{n;s/anc\[n\] = False/anc[n] = True/;}' "$SRC" > "$WORK/mut/m3.py"
grep -q 'anc\[n\] = True' "$WORK/mut/m3.py" && [ "$(grep -c 'anc\[n\] = True' "$WORK/mut/m3.py")" = 2 ] || echo "M3 sed did not apply"
run "M3 cycles classified as members" "$WORK/mut/m3.py"

# M4: landing computed with the wrong sign (3 oddpart(n) - 1 on C, + 1 on Cm)
sed 's/landing = 3 \* odd_part(n) + sign/landing = 3 * odd_part(n) - sign/' "$SRC" > "$WORK/mut/m4.py"
grep -q 'landing = 3 \* odd_part(n) - sign' "$WORK/mut/m4.py" || echo "M4 sed did not apply"
run "M4 landing with wrong sign" "$WORK/mut/m4.py"

# M5: odd-part check compares n with n's membership (tautological leg test) -- must NOT be how the author wrote it;
#     here we instead mutate the (a) leg to compare against odd_part(n) + 2 to confirm the leg has teeth.
sed 's/anc\[n\] == anc\[odd_part(n)\] for n in range(1, LIMIT + 1)/anc[n] == anc[odd_part(n) + 2] for n in range(1, LIMIT - 2)/' "$SRC" > "$WORK/mut/m5.py"
grep -q 'odd_part(n) + 2' "$WORK/mut/m5.py" || echo "M5 sed did not apply"
run "M5 (a) leg compares against a wrong odd number (teeth check on the cousin, where membership is mixed)" "$WORK/mut/m5.py"

# M6: mirror map mutated to 3n+1 (so the cousin leg loses its nonmembers; mixedness check must fail)
sed 's/return n \/\/ 2 if n % 2 == 0 else 3 \* n - 1/return n \/\/ 2 if n % 2 == 0 else 3 * n + 1/' "$SRC" > "$WORK/mut/m6.py"
grep -q 'def c_minus' "$WORK/mut/m6.py" && ! grep -q '3 \* n - 1' "$WORK/mut/m6.py" || echo "M6 sed did not apply"
run "M6 cousin map replaced by 3n+1 (mixedness leg must fail)" "$WORK/mut/m6.py"

# M7: step cap too small -> the program must raise rather than classify
sed 's/MAX_STEPS = 100000/MAX_STEPS = 20/' "$SRC" > "$WORK/mut/m7.py"
run "M7 step cap 20 (must raise, not classify)" "$WORK/mut/m7.py"
