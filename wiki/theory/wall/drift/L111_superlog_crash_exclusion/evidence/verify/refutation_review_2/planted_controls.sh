#!/bin/sh
# Planted controls on the L111 evidence: copy main.py, plant one defect per copy,
# run, and report whether the harness catches it (nonzero exit expected).
#
# Filed copy: the frozen evidence main.py (as it stood on 2026-09-18) is copied
# from its retained copy under evidence/assets/frozen_subject/ beneath the
# repository root located from this file's own path (at review time it was the
# frozen extraction's copy, byte-identical; at filing it was fetched from the
# history), the mutated copies and their outputs are written to
# a fresh temporary folder in place of a `planted/` folder beside this script
# (which now holds the filed unified diffs and the recorded outputs), and
# PYTHONPATH is that repository root (at review time the read-only worktree as
# it stood on 2026-09-18). Mechanical path maintenance at filing and after it;
# the mutations and the checks are unchanged.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../../../../../../.." && pwd)
WORK=$(mktemp -d)
SRC=$WORK/frozen_main.py
cp "$REPO/wiki/theory/wall/drift/L111_superlog_crash_exclusion/evidence/assets/frozen_subject/collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/main.py" "$SRC"
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$REPO
mkdir -p "$WORK"

run() {
  name=$1
  python3 "$WORK/$name.py" > "$WORK/$name.out" 2>&1
  rc=$?
  echo "== $name: exit=$rc; $(grep -c FAIL "$WORK/$name.out") FAIL line(s); summary: $(tail -1 "$WORK/$name.out")"
}

# P1: wrong certificate direction (21 > e^3 = 20.0855)
sed 's/^LB_E3 = 20 .*/LB_E3 = 21/' "$SRC" > "$WORK/p1_lb21.py"
run p1_lb21

# P2: drop the n0^6 factor from the certified display
sed 's/return 3 \*\* (6 \* k) \* LB_E3 \* p \* n0 \*\* 6 >= 2 \*\* (6 \* e)/return 3 ** (6 * k) * LB_E3 * p >= 2 ** (6 * e)/' "$SRC" > "$WORK/p2_no_n0.py"
grep -q 'LB_E3 \* p >= 2' "$WORK/p2_no_n0.py" || echo "p2 sed did not apply"
run p2_no_n0

# P3: tighten to the bare M_p >= 1/n0 floor (drop e^3 and p): 3^k n0 >= 2^e
sed 's/return 3 \*\* (6 \* k) \* LB_E3 \* p \* n0 \*\* 6 >= 2 \*\* (6 \* e)/return 3 ** k * n0 >= 2 ** e/' "$SRC" > "$WORK/p3_bare.py"
grep -q 'return 3 \*\* k \* n0 >= 2 \*\* e' "$WORK/p3_bare.py" || echo "p3 sed did not apply"
run p3_bare

# P4: ride past the total stopping time (odd values repeat): (27, 111) -> (27, 400)
sed 's/rides = \[(27, 111), (703, 170), (64, 6)\]/rides = [(27, 400), (703, 170), (64, 6)]/' "$SRC" > "$WORK/p4_repeat.py"
grep -q '(27, 400)' "$WORK/p4_repeat.py" || echo "p4 sed did not apply"
run p4_repeat

# P5: use the shortcut map T in ride() instead of the charter map C
sed 's/n, k = 3 \* n + 1, k + 1/n, k = (3 * n + 1) \/\/ 2, k + 1/' "$SRC" > "$WORK/p5_shortcut.py"
grep -q '(3 \* n + 1) // 2' "$WORK/p5_shortcut.py" || echo "p5 sed did not apply"
run p5_shortcut

# P6: swap the sign of the 1/6 log p term (p in the denominator): 3^{6k} 20 n0^6 >= 2^{6e} p
sed 's/return 3 \*\* (6 \* k) \* LB_E3 \* p \* n0 \*\* 6 >= 2 \*\* (6 \* e)/return 3 ** (6 * k) * LB_E3 * n0 ** 6 >= 2 ** (6 * e) * p/' "$SRC" > "$WORK/p6_p_wrong_side.py"
grep -q '2 \*\* (6 \* e) \* p' "$WORK/p6_p_wrong_side.py" || echo "p6 sed did not apply"
run p6_p_wrong_side

# P7: break the k_p <= p insertion leg's generator? (cannot: the leg is tautological on ride()).
# Instead show it: replace the check with k_p <= p - 1 (a false statement at p=0 only... p>=0 all cuts)
sed 's/all(c\[1\] <= c\[0\] for c in data))/all(c[1] <= c[0] - 1 for c in data))/' "$SRC" > "$WORK/p7_insertion.py"
grep -q 'c\[0\] - 1' "$WORK/p7_insertion.py" || echo "p7 sed did not apply"
run p7_insertion
