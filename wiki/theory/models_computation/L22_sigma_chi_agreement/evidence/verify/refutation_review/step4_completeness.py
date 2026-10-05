#!/usr/bin/env python3
"""Step 4 of _proof.md checked on integers: every 1 < n <= NMAX with
chi(n) <= 30 must lie in exactly one enumerated first-dip class (level
chi(n), residue n mod 2^chi(n)), and every class whose audited member
n_min <= NMAX must be realized by the scan. Class set from the reviewer's
word/suffix enumeration (indep_audit.residue_of_word), not the author's.
Also reports the maximum chi below 2^20 and below NMAX (harness cap check).
"""
import sys
sys.argv = [sys.argv[0], '30'] + sys.argv[1:]
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 1 << 22
import indep_audit as ia
from indep_scan import sigma_chi

classes = {}
stack = [(0, 0, 0)]
while stack:
    w, j, a = stack.pop()
    if j == 30:
        continue
    j1 = j + 1
    stack.append((w | (1 << j), j1, a + 1))
    if ia.POW3[a] > ia.POW2[j1]:
        stack.append((w, j1, a))
        continue
    r = ia.residue_of_word(w, j1)
    n_min = r if r > 1 else r + ia.POW2[j1]
    classes[(j1, r)] = n_min
print('enumerated classes:', len(classes))

missing = []
hit = set()
max_chi_20 = 0
max_chi = 0
for n in range(2, NMAX + 1):
    s, c = sigma_chi(n)
    if n <= (1 << 20) and c > max_chi_20:
        max_chi_20 = c
    if c > max_chi:
        max_chi = c
    if c <= 30:
        key = (c, n % (1 << c))
        if key not in classes:
            missing.append((n, c))
        else:
            hit.add(key)
            # per-class threshold: every member > 1 is >= n_min
            if n < classes[key]:
                missing.append(('below-n_min', n, c, classes[key]))
should_hit = {k for k, nm in classes.items() if nm <= NMAX}
unhit = should_hit - hit
print(f'scanned 2..{NMAX}: n with chi<=30 outside every enumerated class: {len(missing)} {missing[:5]}')
print(f'classes with n_min <= {NMAX}: {len(should_hit)}; realized by scan: {len(hit & should_hit)}; unrealized: {len(unhit)} {sorted(unhit)[:5]}')
print(f'classes realized but with n_min > NMAX (impossible): {len(hit - should_hit)}')
print(f'max chi for n <= 2^20: {max_chi_20}; max chi for n <= {NMAX}: {max_chi}')
ok = not missing and not unhit and not (hit - should_hit)
print('STEP4 COMPLETENESS', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
