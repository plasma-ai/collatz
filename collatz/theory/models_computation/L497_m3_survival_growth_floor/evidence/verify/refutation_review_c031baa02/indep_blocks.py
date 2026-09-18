#!/usr/bin/env python3
"""Reviewer leg 1 (fresh context): the L+1 interval blocks of L497 (i)
rebuilt by a route different from the author's left-endpoint rule.

Route: represent each circle point P(d) = {d theta'} exactly by the
rational r(d) = 2^d / m^{f(d)} in [1, m) (so P(d) < P(e) iff r(d) <
r(e)), sort the breakpoints d = 0, -1, ..., -L, and then define the
block of every cell as the window occurring at the FIRST index j >= 1
whose point lands in that cell (bisect on the sorted rationals). No
left-endpoint evaluation rule is used anywhere. The word s is built
from the raw definition nu(j) = least a with m^a > 2^j.

Checks:
  1. all L+1 cells are visited by some j <= J (density datum) and the
     visiting-index blocks equal the author's blocks cell by cell;
  2. every window at 1 <= j <= J equals the block of the cell that
     P(j) lands in (interiority: P(j) never equals a breakpoint);
  3. the window at j = 0, (s_1..s_L), is also among the blocks;
  4. for small L the set of blocks equals the set of distinct
     length-L factors of a long prefix of the word (Sturmian count
     L + 1) and every block has ones-count in {f(L), f(L)+1}.
"""

import bisect
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[7] /
                'collatz/theory/models_computation/'
                'L497_m3_survival_growth_floor/evidence'))
import main as author  # noqa: E402  (author's block builder, for comparison only)


def nu(m, j):
    """least a >= 0 with m^a > 2^j (raw definition)."""
    a, p = 0, 1
    t = 1 << j
    while p <= t:
        p *= m
        a += 1
    return a


def word(m, n):
    """s_1..s_n with s_j = nu(j) - nu(j-1)  (statement: f(j) - f(j-1))."""
    return [nu(m, j) - nu(m, j - 1) for j in range(1, n + 1)]


def f_floor(m, d):
    """floor(d theta') exact, any integer d."""
    if d == 0:
        return 0
    if d > 0:
        return nu(m, d) - 1
    # d < 0: floor(d t) = -floor(-d t) - 1  (theta' irrational)
    return -(nu(m, -d) - 1) - 1


def r(m, d):
    """Exact rational representative of P(d): 2^d / m^{f(d)} in [1, m)."""
    fd = f_floor(m, d)
    num = Fraction(2) ** d
    den = Fraction(m) ** fd
    x = num / den
    assert 1 <= x < m, (d, x)
    return x


def run(m, L, J, small_check):
    out = {}
    bps = sorted((r(m, -c), -c) for c in range(0, L + 1))
    keys = [b[0] for b in bps]
    assert len(set(keys)) == L + 1
    # sanity: sorted list starts at P(0) -> r = 1
    assert bps[0][1] == 0 and keys[0] == 1
    s = word(m, J + L + 1)          # s_1 .. s_{J+L+1}
    first_visit = {}                # cell index -> first j
    visit_blocks = {}
    interior_ok = True
    for j in range(1, J + 1):
        x = r(m, j)
        k = bisect.bisect_right(keys, x) - 1
        if x == keys[k]:
            interior_ok = False
        w = tuple(s[j:j + L])       # (s_{j+1} .. s_{j+L})
        if k not in first_visit:
            first_visit[k] = j
            visit_blocks[k] = w
        elif visit_blocks[k] != w:
            out['window constant on cell'] = False
    out['interiority (P(j) never a breakpoint)'] = interior_ok
    out['all cells visited by j <= %d' % J] = len(first_visit) == L + 1
    out['max first-visit index'] = max(first_visit.values())
    # compare to the author's blocks cell by cell (author sorts the
    # same way: idx sorted by P value, so position k = cell k)
    ab = author.interval_blocks(m, L)
    out['visiting-index blocks == author blocks (cell by cell)'] = all(
        visit_blocks.get(k) == ab[k] for k in range(L + 1))
    out['visiting-index blocks == author blocks (as sets)'] = (
        set(visit_blocks.values()) == set(ab))
    # window at j = 0 (s_1 .. s_L) among the blocks
    w0 = tuple(s[0:L])
    out['window at j=0 (s_1..s_L) is a block'] = w0 in set(ab)
    out['window at j=0 is the block of cell 0 (left endpoint P(0))'] = (
        w0 == ab[0])
    # balance
    fL = f_floor(m, L)
    out['ones-counts in {f(L), f(L)+1}'] = all(
        sum(w) in (fL, fL + 1) for w in visit_blocks.values())
    if small_check:
        N = 20000
        s2 = word(m, N + L)
        factors = set(tuple(s2[j:j + L]) for j in range(0, N))
        out['distinct factors of long prefix == blocks (small L)'] = (
            factors == set(ab) and len(factors) == L + 1)
    return out


if __name__ == '__main__':
    ok = True
    for m, L, J, small in [(3, 512, 6000, False), (5, 256, 6000, False),
                           (3, 64, 3000, True), (5, 64, 3000, True),
                           (3, 7, 500, True), (5, 7, 500, True),
                           (3, 1, 50, True), (3, 2, 50, True),
                           (5, 1, 50, True), (5, 2, 50, True)]:
        res = run(m, L, J, small)
        print('m=%d L=%d J=%d' % (m, L, J))
        for k, v in res.items():
            if isinstance(v, bool):
                ok &= v
                print('  [%s] %s' % ('ok' if v else 'FAIL', k))
            else:
                print('  info: %s = %s' % (k, v))
    print('ALL OK' if ok else 'SOME FAIL')
    sys.exit(0 if ok else 1)
