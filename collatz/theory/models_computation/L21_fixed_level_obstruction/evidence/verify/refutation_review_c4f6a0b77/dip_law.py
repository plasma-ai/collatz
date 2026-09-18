#!/usr/bin/env python3
"""Reviewer's checks of L21 clause (ii), the dip law, beyond the
author's k <= 40 range, plus the realization direction of 'exactly'.

1. Append-1 never dips: for every j in 1..JMAX and every a such that
   the parent state (j-1, a) survives (3^a > 2^(j-1), or j = 1), the
   extension a+1 satisfies 3^(a+1) > 2^j. Exhaustive over states, not
   over words.
2. Append-0 first dip iff 2^(j-1) <= 3^a < 2^j: for surviving parents,
   3^a < 2^j together with 3^a > 2^(j-1) (j >= 2) or a = 0 (j = 1).
3. Equality 2^(j-1) = 3^a has the unique solution (a, j) = (0, 1) for
   j <= JMAX (and by unique factorization for all j).
4. At most one a per dyadic octave [2^(j-1), 2^j).
5. Realization for EVERY a >= 0 up to AMAX: the explicit word
   w_a = 1^a 0^(j-1-a) with j = bit_length(3^a) survives every level
   1..j-1 and appending 0 first-dips at level j. This is the direction
   the proof page supports only 'in the computed range'.
6. Level-0 boundary: 3^0 > 2^0 is false; 3^0 < 2^0 is false. Record.
"""

import sys

JMAX = 400
AMAX = 3000


def main():
    ok = True

    def check(name, cond):
        nonlocal ok
        print(f"  [{'ok' if cond else 'FAIL'}] {name}")
        ok = ok and cond

    append1_dips = []
    append0_dips_outside_octave = []
    dipping_a_per_level = {}
    for j in range(1, JMAX + 1):
        for a in range(0, j):  # a <= j-1 ones in j-1 bits
            parent_survives = (j == 1) or (3 ** a > 2 ** (j - 1))
            if not parent_survives:
                continue
            if not (3 ** (a + 1) > 2 ** j):
                append1_dips.append((j, a))
            if 3 ** a < 2 ** j:  # append 0 dips
                dipping_a_per_level.setdefault(j, []).append(a)
                if not (2 ** (j - 1) <= 3 ** a < 2 ** j):
                    append0_dips_outside_octave.append((j, a))
    check(f"append-1 never dips from a surviving parent, j <= {JMAX}",
          not append1_dips)
    check("append-0 first dip only inside the octave 2^(j-1) <= 3^a < 2^j",
          not append0_dips_outside_octave)
    check("at most one dipping a per level",
          all(len(v) == 1 for v in dipping_a_per_level.values()))
    check(f"first-dip levels (state-level) == {{bit_length(3^a)}} within j <= {JMAX}",
          set(dipping_a_per_level) == {(3 ** a).bit_length() for a in range(JMAX)
                                       if (3 ** a).bit_length() <= JMAX})
    equalities = [(a, j) for j in range(1, JMAX + 1) for a in range(0, j + 1)
                  if 2 ** (j - 1) == 3 ** a]
    check(f"equality 2^(j-1) = 3^a only at (a, j) = (0, 1) for j <= {JMAX}",
          equalities == [(0, 1)])

    # Realization witness for every a <= AMAX
    bad = []
    for a in range(0, AMAX + 1):
        j = (3 ** a).bit_length()
        if j - 1 < a:
            bad.append((a, 'j-1 < a'))
            continue
        # prefixes of w_a = 1^a 0^(j-1-a): a_i = min(i, a)
        for i in range(1, j):
            ai = min(i, a)
            if not (3 ** ai > 2 ** i):
                bad.append((a, i))
                break
        else:
            # append 0 at level j: a_j = a, must dip
            if not (3 ** a < 2 ** j):
                bad.append((a, 'no dip at j'))
    check(f"witness 1^a 0^(j-1-a) 0 realizes a first dip at j = bit_length(3^a) for all a <= {AMAX}",
          not bad)
    if bad:
        print("   bad:", bad[:10])

    # Level-0 boundary facts
    print(f"  level-0 boundary: 3^0 > 2^0 is {3**0 > 2**0}; 3^0 < 2^0 is {3**0 < 2**0}; "
          f"3^0 >= 2^0 is {3**0 >= 2**0}")
    check("no j >= 1 has 3^a = 2^j for any a (parity), j <= 400",
          all(3 ** a != 2 ** j for j in range(1, 401) for a in range(0, 300)))

    print("ALL PASS" if ok else "SOME FAIL")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
