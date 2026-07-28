#!/usr/bin/env python3
"""Leg 3 — the LTE closed forms and the symbolic-beyond bound, from
first principles and far past the author's range.

Route: direct big-integer valuation of 3^j -+ 1 to j = 3000 (the
author asserts to 200), valuations by repeated division; the
statement's symbolic bound "the LTE reads are bounded by
2 + log2(K+1)" is checked in its exact integer form
2^v <= 4 (K+1)  <=>  v <= 2 + log2(K+1), with the K+1 = 2^s tightness
cases confirmed to bite (so the check could fail on either side).

Failing inputs: any j <= 3000 where nu2(3^j - 1) differs from
1 (j odd) / 2 + nu2(j) (j even), or nu2(3^j + 1) from 2 (j odd) /
1 (j even); any K <= 3000 where one of the three window reads
exceeds 2 + log2(K+1); a K with nu2(3^(K+1) - 1) = 0. MUTATE=1
tightens the bound to 2^v <= 2 (K+1), which the tight cases
K + 1 = 2^s violate — the leg must exit nonzero.
"""

import os
import sys

FAIL = []


def check(label, ok):
    print(('PASS ' if ok else 'FAIL ') + label)
    if not ok:
        FAIL.append(label)


def nu2(n):
    assert n != 0
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def main():
    mutate = os.environ.get('MUTATE') == '1'
    J = 3000
    slack = 2 if mutate else 4

    pow3 = 1
    forms_ok = bound_ok = pos_ok = True
    tight_seen = 0
    lm = {}
    for j in range(1, J + 1):
        pow3 *= 3
        vm, vp = nu2(pow3 - 1), nu2(pow3 + 1)
        lm[j] = vm
        forms_ok = (forms_ok
                    and vm == (1 if j % 2 else 2 + nu2(j))
                    and vp == (2 if j % 2 else 1))
    check(f'LTE closed forms by direct valuation, j = 1..{J}: '
          'nu2(3^j - 1) = 1 (j odd) / 2 + nu2(j) (j even); '
          'nu2(3^j + 1) = 2 (j odd) / 1 (j even)', forms_ok)

    for K in range(4, J):
        reads = (lm[K], 2 if K % 2 else 1, lm[K + 1])
        for v in reads:
            bound_ok = bound_ok and 2 ** v <= slack * (K + 1)
        if 2 ** max(reads) == 4 * (K + 1):
            tight_seen += 1
        pos_ok = pos_ok and lm[K + 1] >= 1
    check(f'symbolic-beyond bound, K = 4..{J - 1}: all three window '
          'reads v satisfy 2^v <= 4(K+1), i.e. v <= 2 + log2(K+1); '
          f'tight at K+1 = 2^s ({tight_seen} tight cases seen, so the '
          'bound is not slack)', bound_ok and tight_seen > 0)
    check(f'nu2(3^(K+1) - 1) >= 1 at every K = 4..{J - 1} (the '
          'beta_{3x+1} < 0 survival read is always >= 1)', pos_ok)

    print(f'\nleg3: {len(FAIL)} failing check(s)')
    sys.exit(1 if FAIL else 0)


if __name__ == '__main__':
    main()
