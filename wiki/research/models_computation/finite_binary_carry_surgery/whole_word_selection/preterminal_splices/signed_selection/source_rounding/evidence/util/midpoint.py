"""Source-conditioned exact tests of geometric gap rounding.

All candidates come from the source's own odd-gap sequence and a cyclic shift.
No target database supplies a word. Integers in the full target denominator
are tested before any height success is counted.
"""
from .common import require
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from .common import data, phases, cycle, word_of
from .geometric import word, odd_phases, primitive, check

def gaps_of(w):
    require(w[0] == '1', "w[0] == '1'")
    pos = [i for i, bit in enumerate(w) if bit == '1'] + [len(w)]
    return [v - u for u, v in zip(pos, pos[1:])]

def necklace(g):
    return min((tuple(g[i:] + g[:i]) for i in range(len(g))))

def rounded(g, shift):
    """Independently floor/ceil the half-integral cumulative gap sums."""
    k = len(g)
    sums = [0]
    for i in range(k):
        sums.append(sums[-1] + g[i] + g[(i + shift) % k])
    choices = [tuple(range(s // 2, (s + 1) // 2 + 1)) for s in sums[1:-1]]
    for mid in product(*choices):
        s = (0,) + mid + (sum(g),)
        b = [v - u for u, v in zip(s, s[1:])]
        if min(b) >= 1:
            yield b

def exact_round_panel(x, d, m=3):
    src = cycle(x, d, m)
    w = word_of(src)
    g = gaps_of(w)
    A, S, Q = data(w, m)
    D = Q - A
    require(d * S % D == 0, 'd * S % D == 0')
    oldkey = necklace(g)
    seen = set()
    counts = dict(raw=0, distinct=0, changed=0, integral=0, lower=0, nonterminal_lower=0, rational_lower=0)
    hits, height_failures = ({}, [])
    for r in range(1, len(g)):
        for b in rounded(g, r):
            counts['raw'] += 1
            key = necklace(b)
            if key in seen:
                continue
            seen.add(key)
            counts['distinct'] += 1
            if key == oldkey:
                continue
            counts['changed'] += 1
            W = word(b)
            AA, SS, QQ = data(W, m)
            require((AA, QQ) == (A, Q), '(AA, QQ) == (A, Q)')
            integral = d * SS % D == 0
            vals = phases(W, d, m)
            lower = min(vals) > 0 and max(vals) < max(src)
            counts['rational_lower'] += lower
            if not lower and len(height_failures) < 2:
                height_failures.append(dict(r=r, gaps=b, max=str(max(vals))))
            if not integral:
                continue
            require(all((v.denominator == 1 for v in vals)), 'all((v.denominator == 1 for v in vals))')
            require(all((v % 2 == int(bit) for v, bit in zip(vals, W))), 'all((v % 2 == int(bit) for v, bit in zip(vals, W)))')
            counts['integral'] += 1
            if lower:
                counts['lower'] += 1
                if any((a != 2 for a in b)):
                    counts['nonterminal_lower'] += 1
                    hits[min(vals)] = dict(r=r, gaps=b, W=W, S=SS, first=int(vals[0]), max=int(max(vals)))
    print('rounded-source', dict(source=x, d=d, m=m, gaps=g, p=len(w), k=len(g), D=D, paid=gcd(abs(D), S), min_unit=str(F(min(src), d)), max=max(src), counts=counts, hits=hits, height_failures=height_failures), flush=True)

def unit_chamber_panel():
    counts = dict(necklaces=0, chamber=0, paid_chamber=0, shifts=0, paid_success=0, sources_with_paid_success=0)
    fail = []
    success = []
    for threes in combinations(range(17), 5):
        g = [1] * 17
        for i in threes:
            g[i] = 3
        if tuple(g) != necklace(g):
            continue
        counts['necklaces'] += 1
        x = odd_phases(g)
        if min(x) < 3:
            continue
        counts['chamber'] += 1
        A, S, Q = data(word(g))
        D = Q - A
        paid = gcd(D, S)
        require(max(phases(word(g))) < Q and sum(g) < 2 * len(g), 'max(phases(word(g))) < Q and sum(g) < 2 * len(g)')
        if paid == 1:
            continue
        counts['paid_chamber'] += 1
        passes = []
        for r in range(1, len(g)):
            rec = check(g, r)
            counts['shifts'] += 1
            counts['paid_success'] += rec['native_integral']
            if rec['native_integral']:
                passes.append(r)
        record = dict(gaps=g, D=D, paid=paid, d=D // paid, min_unit=str(min(x)), all_passing_shifts=passes)
        if passes:
            counts['sources_with_paid_success'] += 1
            if len(success) < 3:
                success.append(record)
        elif len(fail) < 3:
            fail.append(record)
    print('unit-size-chamber', counts, 'fail', fail, 'success', success, flush=True)

def main():
    unit_chamber_panel()
    for x, d, m in [(13, 1, 5), (17, 1, 5), (5, -1, 3), (17, -1, 3), (647, 233, 3), (1663, 233, 3), (667, 149, 3)]:
        exact_round_panel(x, d, m)
