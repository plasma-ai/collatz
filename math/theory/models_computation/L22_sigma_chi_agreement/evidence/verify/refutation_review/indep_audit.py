#!/usr/bin/env python3
"""Reviewer's independent leg for L22 (structurally distinct from the author's).

Route differences from evidence/main.py:
  * Enumeration is over PARITY WORDS (bits packed LSB-first in an int),
    tracking only the odd count a; the author enumerates residues and
    reads the next parity off 3^a r + rho.
  * The residue class of a word is built by SUFFIX recursion through the
    inverse map, using the modular inverse of 3 mod 2^k (n odd:
    n = (2c - 1) * 3^{-1} mod 2^k; n even: n = 2c mod 2^k), not by
    forward parity splitting.
  * rho is computed by its closed form
    rho = sum_{i : w_i = 1} 2^i * 3^{#ones after i}, not by the
    recurrence rho' = 3 rho + 2^j.
  * EVERY class is confirmed by DIRECT ORBIT ITERATION at its audited
    member n_min: the realized parity word equals w, T^i(n_min) > n_min
    for 1 <= i < j, T^j(n_min) < n_min, and the affine identity
    T^j(n_min) = (3^a n_min + rho) / 2^j holds exactly. That is
    sigma(n_min) = chi(n_min) = j checked on the integer orbit itself.
  * Propagation is spot-checked on other members (n_min + m 2^j).

No import from the shared tools package. Exact integers only.
"""

import sys
import time

JMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30

POW2 = [1 << k for k in range(JMAX + 2)]
POW3 = [3 ** k for k in range(JMAX + 2)]
INV3 = [None] + [pow(3, -1, 1 << k) for k in range(1, JMAX + 2)]


def T(x):
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def residue_of_word(w, j):
    """Residue class mod 2^j whose length-j parity word is w (LSB-first)."""
    r = 0
    for i in range(j - 1, -1, -1):
        k = j - i                     # length of the suffix now included
        mod = POW2[k]
        if (w >> i) & 1:
            r = ((2 * r - 1) * INV3[k]) % mod
        else:
            r = (2 * r) % mod
    return r


def rho_of_word(w, j):
    rho = 0
    ones_after = 0
    for i in range(j - 1, -1, -1):
        if (w >> i) & 1:
            rho += POW2[i] * POW3[ones_after]
            ones_after += 1
    return rho


def word_dp(jmax):
    """f_j(a): survivor words of length j with a ones, 3^{a_i} > 2^i all i<=j."""
    tables = [{0: 1}]
    for j in range(1, jmax + 1):
        nxt = {}
        for a, c in tables[j - 1].items():
            for bit in (0, 1):
                a2 = a + bit
                if POW3[a2] > POW2[j]:
                    nxt[a2] = nxt.get(a2, 0) + c
        tables.append(nxt)
    return tables


def beatty_levels(jmax):
    out = []
    a = 0
    while True:
        lvl = (3 ** a).bit_length()   # floor(a log2 3) + 1
        if lvl > jmax:
            break
        out.append(lvl)
        a += 1
    return out


def main():
    t0 = time.time()
    counts, minima, violations, tight = {}, {}, [], []
    anomalies = []
    nodes = 0
    orbit_checked = 0
    members_checked = 0
    stack = [(0, 0, 0)]  # (word, length j, ones a)
    while stack:
        w, j, a = stack.pop()
        nodes += 1
        if j == JMAX:
            continue
        j1 = j + 1
        # extension by parity 1: always survives (3^{a+1} > 3*2^j > 2^{j+1})
        if POW3[a + 1] > POW2[j1]:
            stack.append((w | (1 << j), j1, a + 1))
        else:
            anomalies.append(('odd-extension-dip', w, j1, a + 1))
        # extension by parity 0: survives iff 3^a > 2^{j+1}
        if POW3[a] > POW2[j1]:
            stack.append((w, j1, a))
            continue
        if POW3[a] == POW2[j1]:
            anomalies.append(('equality-3a-2j', w, j1, a))
        # first dip at level j1 with word w (bit j is 0), odd count a
        r = residue_of_word(w, j1)
        rho = rho_of_word(w, j1)
        d = POW2[j1] - POW3[a]
        if d <= 0:
            anomalies.append(('d-nonpositive', w, j1, a))
        n_min = r if r > 1 else r + POW2[j1]
        literal = r if r >= 1 else POW2[j1]
        margin = n_min * d - rho
        counts[j1] = counts.get(j1, 0) + 1
        if j1 not in minima or margin < minima[j1]:
            minima[j1] = margin
        if margin <= 0:
            violations.append((j1, r, margin))
        if literal * d - rho <= 0:
            tight.append((j1, r, literal, d, rho))
        # direct orbit confirmation at n_min
        x = n_min
        ok = True
        for i in range(j1):
            if (x & 1) != ((w >> i) & 1):
                ok = False
                break
            x = T(x)
            if i + 1 < j1 and not (x > n_min):
                ok = False
                break
        if ok:
            num = POW3[a] * n_min + rho
            ok = (x < n_min) and (num % POW2[j1] == 0) and (num >> j1) == x
        if not ok:
            anomalies.append(('orbit-mismatch', w, j1, a, r, n_min))
        orbit_checked += 1
        # propagation spot checks on other members
        if j1 <= 8 or counts[j1] % 997 == 0:
            for m in (1, 2, 3, 10 ** 6 + 7, 2 ** 40 + 1):
                n = n_min + m * POW2[j1]
                y = n
                good = True
                for i in range(j1):
                    if (y & 1) != ((w >> i) & 1):
                        good = False
                        break
                    y = T(y)
                    if i + 1 < j1 and not (y > n):
                        good = False
                        break
                if good:
                    good = y < n
                if not good:
                    anomalies.append(('member-mismatch', w, j1, n))
                members_checked += 1
    elapsed = time.time() - t0

    tables = word_dp(JMAX)
    predicted = {}
    for j in range(1, JMAX + 1):
        a_dip = [a for a in range(j + 1) if POW2[j - 1] <= POW3[a] < POW2[j]]
        if a_dip:
            c = tables[j - 1].get(a_dip[0], 0)
            if c:
                predicted[j] = c

    print(f'JMAX = {JMAX}; enumeration nodes visited = {nodes}; '
          f'elapsed {elapsed:.1f}s')
    print(f'Beatty levels <= {JMAX}: {beatty_levels(JMAX)} '
          f'({len(beatty_levels(JMAX))} levels)')
    print(f'realized levels: {sorted(counts)}')
    print(f'levels match Beatty: {sorted(counts) == beatty_levels(JMAX)}')
    print(f'30 is a Beatty level: {30 in beatty_levels(40)}; '
          f'31 is: {31 in beatty_levels(40)}')
    total = sum(counts.values())
    print(f'total first-dip classes: {total}')
    print(f'per-level counts equal word DP: {counts == predicted}')
    print('level  count  min_margin')
    for j in sorted(counts):
        print(f'{j:5d} {counts[j]:8d} {minima[j]}')
    print(f'violations at least member exceeding 1: {len(violations)} '
          f'{violations[:5]}')
    print(f'tight points at literal least member: {tight}')
    print(f'orbit-confirmed classes: {orbit_checked}; '
          f'extra members checked: {members_checked}')
    print(f'anomalies: {len(anomalies)} {anomalies[:5]}')
    all_ok = (not anomalies and not violations and counts == predicted
              and sorted(counts) == beatty_levels(JMAX)
              and orbit_checked == total)
    if JMAX >= 30:
        all_ok = all_ok and total == 1166059 and tight == [(2, 1, 1, 1, 1)]
        print(f'total == 1166059: {total == 1166059}')
        print(f'unique tight point is (level 2, residue 1): '
              f'{tight == [(2, 1, 1, 1, 1)]}')
        print(f'anchors: L1={minima.get(1)} L2={minima.get(2)} '
              f'L18={minima.get(18)} L29={minima.get(29)}')
        print(f'anchors match statement (2, 4, 43253760, 24159191040): '
              f'{(minima.get(1), minima.get(2), minima.get(18), minima.get(29)) == (2, 4, 43253760, 24159191040)}')
    print('INDEPENDENT AUDIT', 'PASS' if all_ok else 'FAIL')
    sys.exit(0 if all_ok else 1)


if __name__ == '__main__':
    main()
