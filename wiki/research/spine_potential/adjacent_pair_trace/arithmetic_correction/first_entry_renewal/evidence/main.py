"""Exact finite evidence for stopped renewal and source-retaining transport.

Checks finite first entries, 54 renewals, the 43--45 window, six source
censuses, dual witnesses, Haar/pair and integer-lattice recursions, the
rectangle overlap, phase-zero pairs, positive-carry trace loss, and controls.
Python integers and Fraction are exact. No finite check proves no divergence
or an asymptotic moment bound. Run from the repository root; expected runtime
is under two minutes. --quick reduces the Haar maximum depth from 13 to 8,
rectangle enumeration from 9 to 6, and omits the six 200000-source censuses.
"""
from __future__ import annotations

import json
from array import array
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def step(x, multiplier=3, offset=1):
    return (multiplier*x+offset)//2 if x % 2 else x//2


def prefix(n, depth):
    xs, clocks = [n], [F(1)]
    for _ in range(depth):
        clocks.append(clocks[-1]*(F(3, 2) if xs[-1] % 2 else F(1, 2)))
        xs.append(step(xs[-1]))
    return xs, clocks


def completed_orbit(y):
    seen = set()
    x, m, p = y, 0, 0
    while x not in seen:
        require(m <= 100000, 'finite orbit completion guard exhausted')
        seen.add(x)
        yield x, m, p
        p += x % 2
        x = step(x)
        m += 1


def inverse(x, depth):
    rows = [(x, 0)]
    for _ in range(depth):
        rows = [(2*y, p) for y, p in rows] + [
            ((2*y-1)//3, p+1) for y, p in rows if y % 3 == 2]
    require(len({y for y, _ in rows}) == len(rows), 'duplicate fixed-depth source')
    return rows


@lru_cache(maxsize=None)
def green(x, depth, q, harmonic):
    total = F(0)
    rows = [(x, 0)]
    for d in range(depth+1):
        total += sum(q**d*F(3**p, 2**d*(y if harmonic else 1)) for y, p in rows)
        rows = [(2*y, p) for y, p in rows] + [
            ((2*y-1)//3, p+1) for y, p in rows if y % 3 == 2]
    return total


def renewal_checks(fixtures):
    xs, clocks = prefix(27, 59)
    require(len(set(xs)) == len(xs), '27 prefix repeats')
    pos = {x: j for j, x in enumerate(xs)}
    sides = {}
    for s, x in enumerate(xs[:-1]):
        if x % 2:
            sides[s] = (3*x+1, F(1, 2))
        elif x % 6 == 4:
            sides[s] = ((x-1)//3, F(3, 2))
    for s, (z, _) in sides.items():
        require(step(z) == xs[s+1] and z not in pos, 'incorrect side predecessor')
    groups = {}
    for y in range(1, 65):
        if y in pos:
            groups.setdefault('backbone', []).append([y, pos[y]])
            continue
        entry = next(((x, m, p) for x, m, p in completed_orbit(y) if x in pos), None)
        if entry is None:
            groups.setdefault('never', []).append(y)
        else:
            x, m, p = entry
            groups.setdefault(str(pos[x]), []).append([y, m, p])
    require(groups == fixtures['groups64'], 'first-entry groups through 64 differ')
    count = 0
    for n in (5, 12, 20):
        for h in (n-2, n, n+4):
            for q in (F(1), F(1, 2), F(9, 10)):
                for harmonic in (False, True):
                    def source(y):
                        return F(1, y) if harmonic else F(1)
                    rhs = sum(q**(n-j)*clocks[n]/clocks[j]*source(xs[j])
                              for j in range(max(0, n-h), n+1))
                    if h >= n:
                        rhs += q**n*clocks[n]*(green(xs[0], h-n, q, harmonic)-source(xs[0]))
                    for s, (z, edge) in sides.items():
                        if s < n and h >= n-s:
                            rhs += (q**(n-s)*edge*clocks[n]/clocks[s+1]
                                    *green(z, h-n+s, q, harmonic))
                    require(rhs == green(xs[n], h, q, harmonic), 'stopped renewal fails')
                    count += 1
    require(count == 54, 'renewal coverage')
    green.cache_clear()
    targets = {sides[s][0] for s in (43, 44)}
    require(targets == {6154, 9232}, 'window endpoints')
    maxima = {z: F(1) for z in targets}
    for y in range(1, max(targets)+1):
        for x, m, p in completed_orbit(y):
            if x in maxima:
                maxima[x] = max(maxima[x], F(3**p, 2**m))
    require(all(v == 1 for v in maxima.values()), 'all-depth window maximum')
    payment = sum(maxima[sides[s][0]]*sides[s][1]/clocks[s+1] for s in (43, 44))
    require(payment == F(fixtures['window_payment']) < F(1, 100), 'window payment')
    require(clocks[45]/clocks[43] == F(9, 4), 'window clock ratio')


def climbing_prefix(n):
    xs, seen = [n], {n}
    while True:
        x = step(xs[-1])
        require(x not in seen and len(xs) <= 100000, 'climbing prefix did not complete')
        xs.append(x)
        seen.add(x)
        if x < n:
            return xs


def far_census(fixtures):
    for expected in fixtures['far_census']:
        xs = climbing_prefix(expected['start'])
        pos = {x: j for j, x in enumerate(xs)}
        memo, groups = dict(pos), {}
        for y in range(1, 200001):
            if y not in memo:
                path, seen, x = [], set(), y
                while x not in memo and x not in seen:
                    require(len(path) <= 100000, 'source census guard exhausted')
                    path.append(x)
                    seen.add(x)
                    x = step(x)
                label = memo.get(x, -1)
                for z in path:
                    memo[z] = label
            j = memo[y]
            if j >= 0 and y not in pos and j not in groups:
                groups[j] = y
        counts = {str(c): sum(j > 0 and xs[j] > c*y for j, y in groups.items())
                  for c in (4, 16, 64)}
        attachments = Counter()
        for j, y in groups.items():
            if j:
                k = next((k for k, x in enumerate(xs) if 2*y <= 2*x <= 3*y), None)
                if k is not None:
                    attachments[k] += 1
        require(len(groups) == expected['basins'], 'occupied group count')
        require(counts == expected['ratio_counts'], 'far-climber count')
        witnesses = {27: (41, 159, 911), 4095: (14, 1819, 132860),
                     65535: (18, 32767, 10761680)}
        if expected['start'] in witnesses:
            j, y, entrance = witnesses[expected['start']]
            require(groups[j] == y and xs[j] == entrance, 'least-source entrance witness')
        require(max(attachments.values(), default=0) == expected['max_assignment_multiplicity'],
                'comparable-state multiplicity')


def dual_and_controls():
    for k in (1, 2, 4):
        for j in (0, 1, 2):
            h = 3**k*(2*j+1)
            x, y = 2**h, (2**(h+1)-1)//3
            require(step(y) == x and x % 3**k == y % 3**k == 3**k-1,
                    'finite-profile full conductor')
            require(F(9, 4)*y > x, 'finite-profile theta=1/2 edge obstruction')
    for h in (14, 32, 50):
        x = 2**h
        require((x+5) % 27 == 0, 'valuation family conductor')
        r = (x+5)//27
        ys, cs = prefix(24*r-5, 3)
        require([y % 2 for y in ys[:-1]] == [1, 1, 0] and ys[-1] == x,
                'valuation reset word')
        require(cs[-1] == F(9, 8) and (ys[0]+1) % 3 and (x+1) % 3,
                'valuation endpoints')
        require(F(81, 64)*(ys[0]+1) > x+1, 'valuation profile theta=1/2 obstruction')
    for k in (4, 8, 16, 32, 64, 128):
        n, x = (2**k-1)//3, (2**k-1)//3
        for _ in range(k):
            require(x % 2 == 1, 'five-multiplier odd word')
            x = step(x, multiplier=5)
        require(x == (5**k-1)//3, 'five-multiplier endpoint')
        ratio = F(2, 5)*F(5**k, 2**k)**2/(x*(k+1))
        if k == 128:
            require(ratio > 2*10**10, 'five-multiplier quantitative control')
    for turns in (1, 8, 64):
        x, c = 5, F(1)
        for _ in range(3*turns):
            c *= F(3, 2) if x % 2 else F(1, 2)
            x = step(x, offset=-1)
        require(x == 5 and c == F(9, 8)**turns, 'minus cycle')
    for y in range(1, 33):
        x = y
        for m in range(1, 13):
            x = 2*x+1
            require(x == 2**m*(y+1)-1 and F(2**m, x) > F(1, y+1), 'affine ray')


def haar_pair(arr, a, b):
    q = len(arr)
    return F(sum(v*arr[(a*x+b) % q] for x, v in enumerate(arr)), q)


def haar_children(a, b):
    if a == 1:
        rows = [(1, 2*b, 1), (3, 1+2*b, 1), (3, 1-2*b, 1)]
        if b % 3 == 0:
            rows.append((1, 2*b//3, 3))
    else:
        require(a % 3 == 0, 'Haar-pair slope domain')
        rows = [(a, 2*b, 1), (3*a, a+2*b, 1)]
        if b % 3 == 2:
            rows.extend([(a//3, (2*b-1)//3, 3), (a, (a+2*b-1)//3, 3)])
    return rows


def haar_checks(max_depth):
    old, diagonal = array('Q', [1]), array('Q', [1])
    old_e, old_c, pair_count = F(1), F(1), 0
    for m in range(1, max_depth+1):
        q = len(old)
        cur = array('Q', (old[2*x % q] + (3*old[((2*x-1)//3) % q]
                         if x % 3 == 2 else 0) for x in range(3*q)))
        diag = array('Q', (diagonal[2*x % q] + (9*diagonal[((2*x-1)//3) % q]
                          if x % 3 == 2 else 0) for x in range(3*q)))
        require(sum(cur) == 3*q*2**m, 'complete-period first moment')
        require(sum(diag) == 3*q*4**m, 'complete-period diagonal')
        e = haar_pair(cur, 1, 0)/4**m
        c = haar_pair(cur, 3, 1)/4**m
        require(e == old_e+old_c/2, 'critical square identity')
        require(c == (haar_pair(old, 3, 2)+haar_pair(old, 9, 5))/4**m, 'focal pair recursion')
        require(F(cur[-1], 2**m) >= F(3, 2)**m, 'unrestricted affine-pair obstruction')
        if m == 1:
            require(haar_pair(cur, 3, 2)/4 == 2 and haar_pair(cur, 9, 5)/4 == 2,
                    'false scalar closure witness')
        if m <= 7:
            for a in (1, 3, 9, 27):
                for b in range(-12, 13):
                    rhs = sum(w*haar_pair(old, aa, bb) for aa, bb, w in haar_children(a, b))
                    require(haar_pair(cur, a, b) == rhs, 'general Haar-pair recursion')
                    pair_count += 1
        old, diagonal, old_e, old_c = cur, diag, e, c
    require(pair_count == 700, 'Haar-pair coverage')


def ceildiv(a, b):
    return -((-a)//b)


def lattice_children(a, b, c, d, lo, hi):
    yield 1, (2*a, 2*b, 2*c, 2*d, lo, hi)
    for e, f in ((0, 1), (1, 0), (1, 1)):
        for r in range(3):
            if (e and (a*r+b) % 3 != 2) or (f and (c*r+d) % 3 != 2):
                continue
            ll, hh = ceildiv(lo-r, 3), (hi-r)//3
            if ll <= hh:
                aa, bb = (2*a, (2*a*r+2*b-1)//3) if e else (6*a, 2*a*r+2*b)
                cc, dd = (2*c, (2*c*r+2*d-1)//3) if f else (6*c, 2*c*r+2*d)
                yield 3**(e+f), (aa, bb, cc, dd, ll, hh)


@lru_cache(maxsize=None)
def lattice_num(m, a, b, c, d, lo, hi):
    if lo > hi:
        return 0
    require(a > 0 and c > 0 and a*lo+b > 0 and c*lo+d > 0, 'positive affine arguments')
    if m == 0:
        return hi-lo+1
    return sum(w*lattice_num(m-1, *state)
               for w, state in lattice_children(a, b, c, d, lo, hi))


def lattice_checks():
    cases = ((1, 0, 1, 0, 1, 24), (6, 4, 2, 1, 0, 19),
             (1, 0, 3, 1, 3, 23), (3, -1, 1, 0, 1, 17), (1, 0, 1, 0, 27, 27))
    checked = 0
    for m in range(7):
        def snum(x):
            return sum(3**p for _, p in inverse(x, m))
        for a, b, c, d, lo, hi in cases:
            direct = sum(snum(a*v+b)*snum(c*v+d) for v in range(lo, hi+1))
            require(lattice_num(m, a, b, c, d, lo, hi) == direct, 'moving-lattice pair')
            checked += 1
        lattice_num.cache_clear()
    require(checked == 35, 'lattice coverage')
    for k in range(1, 13):
        x, y = 3**k-1, 2**k-1
        xs, clocks = prefix(y, k)
        zs, other = prefix(3*y+1, k)
        require(xs[-1] == zs[-1] == x and clocks[-1] == 3*other[-1] == F(3, 2)**k,
                'complete all-odd conductor and its partner')


def words(depth):
    rows = [(0, 0, 0)]
    for m in range(depth):
        rows = rows + [(p+1, 3*b+2**m, w+2**m) for p, b, w in rows]
    return rows


def rectangle_checks(max_depth):
    expected = (0, 0, 0, 1, 5, 17, 49, 130, 328)
    for m in range(1, max_depth+1):
        rows, count, overlap = words(m), 0, F(0)
        for i, (p, b, _) in enumerate(rows):
            for q, d, _ in rows[:i]:
                if (b-d) % 3**min(p, q):
                    continue
                length = min(b+3**p, d+3**q)-max(b, d)
                if length > 0:
                    count += 1
                    overlap += F(length, 2**m*3**max(p, q))
        require(count == expected[m-1], 'rectangle overlap count')
        if m == 4:
            require(overlap == F(1, 48) and 1+2*overlap == F(25, 24), 'rectangle overlap area')
    require(prefix(19, 4)[0] == [19, 29, 44, 22, 11], 'first positive overlap source')
    require(prefix(56, 4)[0] == [56, 28, 14, 7, 11], 'second positive overlap source')
    xs, _ = prefix(11, 11)
    require(xs[-2:] == [1, 2] and 11 not in xs[1:], 'noncyclic overlap endpoint')


def trace_and_phases(fixtures):
    states = {y: (y, F(1)) for y in range(1, 129)}
    previous, loss = None, None
    for m in range(15):
        mass = sum((a/x)**2 for x, a in states.values())
        require(all(a*y <= x for y, (x, a) in states.items()), 'source-tail majorant')
        if previous is not None:
            require(mass == previous-loss, 'exact normalized trace loss')
        loss = sum((a/x)**2*F(6*x+1, (3*x+1)**2) for x, a in states.values() if x % 2)
        previous = mass
        measure = {}
        for x, a in states.values():
            measure[x] = measure.get(x, F(0))+(a/x)**2
        new = {y: (step(x), a*(F(3, 2) if x % 2 else F(1, 2)))
               for y, (x, a) in states.items()}
        new_measure = {}
        for x, a in new.values():
            new_measure[x] = new_measure.get(x, F(0))+(a/x)**2
        for x in new_measure:
            rhs = measure.get(2*x, F(0))
            if x % 3 == 2:
                rhs += F(2*x-1, 2*x)**2*measure.get((2*x-1)//3, F(0))
            require(rhs == new_measure[x], 'endpoint trace transport')
        states = new
    expected = {row['m']: row for row in fixtures['phases']}
    sources, x, p0 = {y: (y, 0) for y in range(1, 2049)}, 27, 0
    for m in range(60):
        if m in expected:
            terms = {y: F(3**p, 3**p0*y) for y, (z, p) in sources.items() if z == x}
            require(terms[27] == F(1, 27) and terms[82] == F(1, 246), 'original phase-zero atoms')
            total = sum(terms.values())
            off = total**2-sum(v*v for v in terms.values())
            row = expected[m]
            require(row['endpoint'] == x and row['source_cap'] == 2048
                    and row['sources'] == len(terms) and F(row['sum']) == total
                    and F(row['off_diagonal']) == off, 'phase-zero fixture')
            require(off >= F(2, 3*27*82), 'inherited off-diagonal boundary')
        p0 += x % 2
        x = step(x)
        sources = {y: (step(z), p+z % 2) for y, (z, p) in sources.items()}


def main():
    args = evidence_parser(__doc__).parse_args()
    fixtures = json.loads((ASSETS / 'finite_fixtures.json').read_text())
    checker = Checker()
    checks = [
        ('54 renewals, first entries through 64, all-depth window maxima', lambda: renewal_checks(fixtures)),
        ('noncyclic dual-profile witnesses and signed/multiplier controls', dual_and_controls),
        ('critical Haar moments and 700 coupled substitutions', lambda: haar_checks(8 if args.quick else 13)),
        ('35 moving-lattice identities and twelve all-odd conductors', lattice_checks),
        ('real-ternary overlaps and two actual sources at endpoint 11', lambda: rectangle_checks(6 if args.quick else 9)),
        ('finite-source exact trace loss and synchronous phases', lambda: trace_and_phases(fixtures)),
    ]
    if not args.quick:
        checks.append(('six complete first-entry censuses through source 200000', lambda: far_census(fixtures)))
    else:
        print('QUICK: reduced Haar/rectangle depth; 200000-source censuses omitted.')
    for label, run in checks:
        try:
            run()
        except Exception as exc:
            checker.check(label, False, str(exc))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
