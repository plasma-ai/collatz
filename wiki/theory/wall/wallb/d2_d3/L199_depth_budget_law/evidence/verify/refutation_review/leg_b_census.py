#!/usr/bin/env python3
"""Leg B of the L199 refutation review: the horizon endpoint-depth census.

Independent of the author program. Exact integer arithmetic only.

Route. The author program iterates T for k0 = n - 1 steps from every
start in [2^(n-1), 2^n). This leg never iterates a block member. It
walks the residue tree of the window instead: a node is a class
r mod 2^i together with T^i(r) and the odd count o of r's i-window;
its two children r and r + 2^i have i-th iterates T^i(r) and
T^i(r) + 3^o (the lift identity), whose parities give the next letter.
At depth k0 = n - 1 the unique block member of the class r mod 2^(n-1)
is x = 2^(n-1) + r, and its endpoint is T^(n-1)(r) + 3^o, read off the
node without touching x. A wrong letter rule or a wrong lift would
corrupt every histogram, so the two routes do not share a bug class.

Checks the statement's census sentences at n in {16, 18, 20} and prints
the full histograms; also tabulates the maximum horizon depth for
n = 4..22, which must be nondecreasing (doubling a start keeps its
horizon endpoint: T(2x) = x and floor(log2 2x) = floor(log2 x) + 1).

Run from the repository root (about a minute):
    uv run --no-sync python \
      wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/leg_b_census.py
"""

import sys

from tools import Checker


def nu2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def census(n):
    k0 = n - 1
    hist = {}
    # stack of (i, r, T^i(r), o)
    stack = [(0, 0, 0, 0)]
    pow3 = [3 ** j for j in range(k0 + 1)]
    while stack:
        i, r, y, o = stack.pop()
        if i == k0:
            end = y + pow3[o]
            d = nu2(end + 1)
            hist[d] = hist.get(d, 0) + 1
            continue
        for b in (0, 1):
            rb = r + (b << i)
            yb = y + b * pow3[o]
            if yb & 1:
                stack.append((i + 1, rb, (3 * yb + 1) >> 1, o + 1))
            else:
                stack.append((i + 1, rb, yb >> 1, o))
    return hist


def main():
    checker = Checker()
    hists = {}
    maxima = []
    for n in range(4, 23):
        h = census(n)
        hists[n] = h
        maxima.append((n, max(h)))
        assert sum(h.values()) == 1 << (n - 1)
    for n in (16, 18, 20):
        h = hists[n]
        row = ', '.join(f'{d}:{h[d]}' for d in sorted(h))
        print(f'  n = {n}: depth histogram {row}')
    print('  max horizon depth by n: '
          + ', '.join(f'{n}:{m}' for n, m in maxima))
    h18 = hists[18]
    checker.check('n = 18 histogram leads 65359, 33018, 16395',
                  (h18.get(0), h18.get(1), h18.get(2))
                  == (65359, 33018, 16395))
    checker.check('n = 18: exactly one member reaches depth 15 = k0 - 2, '
                  'and 15 is the maximum',
                  h18.get(15) == 1 and max(h18) == 15)
    checker.check('n = 16 and n = 20 censuses are exhaustive with maximum '
                  'depth >= 10',
                  all(sum(hists[n].values()) == 1 << (n - 1)
                      and max(hists[n]) >= 10 for n in (16, 20)))
    checker.check('maximum horizon depth is nondecreasing in n (n = 4..22)',
                  all(maxima[i][1] <= maxima[i + 1][1]
                      for i in range(len(maxima) - 1)))
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
