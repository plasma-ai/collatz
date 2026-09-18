#!/bin/sh
# Reviewer leg 4: planted-control attempts on COPIES of the author's
# evidence/main.py (the extraction is never modified).  Each mutant
# must exit nonzero in --quick mode; a mutant that stays green names a
# leg with no failing input.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
SRC=$HERE/../../main.py
W=$(mktemp -d)
export PYTHONPATH=$(cd "$HERE/../../../../../../.." && pwd)
mkdir -p "$W"
fail=0
run_mutant() {
  name=$1; shift
  f="$W/$name.py"
  cp "$SRC" "$f"
  for sub in "$@"; do
    python3 - "$f" "$sub" <<'EOF'
import sys
path, sub = sys.argv[1], sys.argv[2]
old, new = sub.split('@@@')
src = open(path).read()
assert src.count(old) >= 1, ('pattern not found', old)
open(path, 'w').write(src.replace(old, new, 1))
EOF
  done
  out=$(python3 "$f" --quick 2>&1); code=$?
  fails=$(printf '%s\n' "$out" | grep -c '\[FAIL\]')
  if [ "$code" -ne 0 ]; then
    printf '  [ok]   mutant %-28s exit %d, %d failing checks: %s\n' "$name" "$code" "$fails" "$(printf '%s\n' "$out" | grep '\[FAIL\]' | sed 's/^ *\[FAIL\] //' | tr '\n' ';' | cut -c1-200)"
  else
    printf '  [BAD]  mutant %-28s exit 0 (stayed green)\n' "$name"; fail=1
  fi
}

# M1: drop the y = -1 special case of the block rule
run_mutant drop_y_minus_1 'i - 1 + c_neg == -1@@@False'
# M2: evaluate blocks at the RIGHT limit instead (y = 0 -> 1, y = -1 -> 0):
#     letter = 1 iff y == 0 or P(y) > P(-1)
run_mutant right_endpoint_rule 'i - 1 + c_neg == -1@@@i - 1 + c_neg == 0'
# M3: reverse the letter comparison
run_mutant reversed_letter 'cmp_points(m, i - 1 + c_neg, -1, cache) > 0@@@cmp_points(m, i - 1 + c_neg, -1, cache) < 0'
# M4: forward DP forgets to kill the excess-0 down child
run_mutant no_death_forward '            g = [g[e] + g[e + 1] for e in range(len(g) - 1)] + [g[-1]]@@@            g = [g[0]] + [g[e] + g[e + 1] for e in range(len(g) - 1)] + [g[-1]]'
# M5: backward covector forgets death (u[-1] := u[0])
run_mutant no_death_backward '(u[e - 1] if e >= 1 else 0)@@@(u[e - 1] if e >= 1 else u[0])'
# M6: threshold nudged to the control value
run_mutant threshold_up '(3, 64, (9, 5), (15, 8), 1000)@@@(3, 64, (15, 8), (16, 8), 1000)'
# M7: known prefix corrupted
run_mutant bad_prefix '367, 734)@@@367, 735)'
# M8: survivor recursion off by one letter
run_mutant recursion_off_by_one '        if word[j] == 0:@@@        if word[j - 1] == 0:'
# M9: one breakpoint dropped (L blocks instead of L+1)
run_mutant drop_breakpoint 'idx = sorted(range(-L, 1),@@@idx = sorted(range(-L + 1, 1),'
# M10: word regenerated with the letter inverted in the sweep
run_mutant sweep_word_inverted '        letters.append(stepped)@@@        letters.append(1 - stepped)'
# M11: floor_theta wrong for negative d (drop the -1)
run_mutant floor_negative 'return -floor_theta(m, -d, cache) - 1@@@return -floor_theta(m, -d, cache)'
# M12: brute force uses >= (boundary collision) -- must not change counts
#      (m^a = 2^i impossible), so this one is EXPECTED to stay green: it
#      is a probe of the parity remark, not a control.
echo 'probe (expected green): brute force with >= instead of >'
f="$W/probe_ge.py"; cp "$SRC" "$f"
python3 - "$f" <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
s = s.replace('if pm > p2:                      # extend by 0', 'if pm >= p2:                      # extend by 0', 1)
s = s.replace('if pm * m > p2:                  # extend by 1', 'if pm * m >= p2:                  # extend by 1', 1)
open(p, 'w').write(s)
EOF
python3 "$f" --quick >/dev/null 2>&1 && echo '  [ok]   probe_ge stayed green (m^a = 2^i never occurs)' || echo '  [??]   probe_ge went red'
[ $fail -eq 0 ] && echo 'ALL MUTANTS RED' || echo 'SOME MUTANT STAYED GREEN'
exit $fail
