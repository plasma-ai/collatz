#!/usr/bin/env python3
"""Refutation review 4 of L115, leg W: the part (ii) window certificates
rebuilt by a route disjoint from the evidence program.

Route (independent of evidence/util/fragments.py):
  * driving word: s_j = 1 iff some power m^a (a >= 1) has bit length j
    (L47 (i): a power of m lies in (2^(j-1), 2^j)); no nu iteration;
  * blocks: the distinct length-L windows (s_(j+1), ..., s_(j+L)) of
    the ACTUAL driving word for j = 1..N, collected by sliding, not the
    circle-partition sort; the run requires exactly L + 1 of them (the
    Sturmian factor count) and compares the set with L497 (i)'s
    interval-block count;
  * column sums: the full (E+1) x (E+1) truncated window product built
    FORWARD (W <- M_(w_i) W, letters in reading order) by row
    operations, then summed over rows; the evidence uses one backward
    row-vector pass instead.

For each recorded certificate of the frozen statement (m = 3, L = 512;
m = 5, L = 256) it checks the exact integer inequality
mincol den^L > num^L (lower) / maxcol den^L < num^L (upper), prints the
extreme rates mincol^(1/L), maxcol^(1/L) in the claim's own units, and
checks the derived sentences: the certified set {2, 4, 5, 6} (upper
num/den < 19/10), the crossing E0 = 12 (first lower certificate
reaching 19/10), and the m = 5, E = 32 vacuity (511/256 fails).

Exact integers throughout (Decimal only for the printed rates).
Rerun from the repository root:
    uv run --no-sync python \
      wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/r4_windows.py
Exit 0 iff every check passes. Runtime about one to two minutes.
"""

import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60

CERTS = {
    3: (512, {2: ((5, 3), (7, 4)), 4: ((9, 5), (28, 15)),
              5: ((28, 15), (17, 9)), 6: ((15, 8), (243, 128)),
              7: ((15, 8), (39, 20)), 8: ((17, 9), (39, 20)),
              12: ((19, 10), (39, 20)), 16: ((19, 10), (39, 20)),
              24: ((19, 10), (63, 32)), 32: ((19, 10), (63, 32)),
              48: ((19, 10), (255, 128))}),
    5: (256, {2: ((7, 4), (9, 5)), 4: ((15, 8), (39, 20)),
              8: ((19, 10), (63, 32)), 16: ((19, 10), (255, 128)),
              32: ((19, 10), (2, 1))}),
}

FAIL = []


def check(label, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + label)
    if not ok:
        FAIL.append(label)


def driving_string(m, K):
    """'s_2 s_3 ... s_K' as a 0/1 string via bit lengths of m^a."""
    hits = set()
    p = m
    while p.bit_length() <= K:
        hits.add(p.bit_length())
        p *= m
    return ''.join('1' if j in hits else '0' for j in range(2, K + 1))


def windows(m, L, N):
    s = driving_string(m, N + L + 2)
    # s[i] is s_(i+2); window j is s_(j+1..j+L) = s[j-1 : j-1+L]
    return sorted({s[j - 1:j - 1 + L] for j in range(1, N + 1)})


def forward_colsums(block, E):
    W = [[1 if r == c else 0 for c in range(E + 1)] for r in range(E + 1)]
    for ch in block:
        if ch == '0':   # non-jump: g'(e) = g(e) + g(e-1), E -> E+1 dropped
            W = [W[0]] + [[x + y for x, y in zip(W[e], W[e - 1])]
                          for e in range(1, E + 1)]
        else:           # jump: g'(e) = g(e) + g(e+1), down-child of 0 dropped
            W = [[x + y for x, y in zip(W[e], W[e + 1])]
                 for e in range(E)] + [W[E]]
    return [sum(W[r][c] for r in range(E + 1)) for c in range(E + 1)]


def rate(x, L):
    return (Decimal(x).ln() / L).exp()


def main():
    summary = {}
    for m, (L, certs) in CERTS.items():
        N = 1
        while True:
            N *= 2
            blocks = windows(m, L, N)
            if len(blocks) == L + 1 or N > 1 << 20:
                break
        check(f'm = {m}, L = {L}: the actual driving word shows exactly '
              f'{L + 1} distinct length-{L} windows (found by j <= {N})',
              len(blocks) == L + 1)
        # Sturmian bound: one more doubling must not add a window
        check(f'm = {m}: doubling the scan (j <= {2 * N}) adds no window',
              len(windows(m, L, 2 * N)) == L + 1)
        for E, ((ln, ld), (un, ud)) in sorted(certs.items()):
            mn = mx = None
            for w in blocks:
                cs = forward_colsums(w, E)
                mn = min(cs) if mn is None else min(mn, min(cs))
                mx = max(cs) if mx is None else max(mx, max(cs))
            lo_ok = mn * ld ** L > ln ** L
            up_ok = mx * ud ** L < un ** L
            summary[(m, E)] = (mn, mx)
            print(f'    m={m} E={E:2d}: rate(mincol)={rate(mn, L):.6f} '
                  f'rate(maxcol)={rate(mx, L):.6f}  lower {ln}/{ld} '
                  f'upper {un}/{ud}')
            check(f'm = {m}, E = {E}: lower {ln}/{ld} passes and upper '
                  f'{un}/{ud} passes (1 < num/den <= 2)',
                  lo_ok and up_ok and 1 < Fraction(un, ud) <= 2
                  and Fraction(ln, ld) > 1)
    # derived sentences of parts (ii) and (iii)
    certified = sorted(E for E, (_, (un, ud)) in CERTS[3][1].items()
                       if 10 * un < 19 * ud)
    check('certified set (m = 3 upper certificate < 19/10) is {2, 4, 5, 6}',
          certified == [2, 4, 5, 6])
    crossing = min(E for E, ((ln, ld), _) in CERTS[3][1].items()
                   if 10 * ln >= 19 * ld)
    check('first recorded lower certificate reaching 19/10 is at E0 = 12',
          crossing == 12)
    mn12, _ = summary[(3, 12)]
    check('E0 = 12 lower certificate is genuinely 19/10 (mincol_12 '
          '10^512 > 19^512)', mn12 * 10 ** 512 > 19 ** 512)
    _, mx32 = summary[(5, 32)]
    check('m = 5, E = 32: 511/256 fails as an upper certificate '
          '(maxcol 256^256 >= 511^256), 2/1 passes',
          mx32 * 256 ** 256 >= 511 ** 256 and mx32 < 2 ** 256)
    print('ALL PASS' if not FAIL else f'{len(FAIL)} FAILED')
    return 1 if FAIL else 0


if __name__ == '__main__':
    sys.exit(main())
