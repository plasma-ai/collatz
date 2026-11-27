"""Finite exact checks for binary carry coverage and literal quotient boundaries.

Run with uv run --no-sync python and this path from the repository root.
All inputs are retained beside this program. No cached discovery is read.
"""

import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
ABSORBER = (1, 1)


def check(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)


def step(x, a=3, b=1):
    return (a*x+b)//2 if x % 2 else x//2


def path(x, length):
    word = ''
    values = [x]
    for _ in range(length):
        word += 'O' if x % 2 else 'E'
        x = step(x)
        values.append(x)
    return word, values


def affine(word):
    q = B = 0
    for i, ch in enumerate(word):
        if ch == 'O':
            B = 3*B+2**i
            q += 1
        elif ch != 'E':
            raise ValueError('nonbinary parity letter')
    return F(3**q, 2**len(word)), F(B, 2**len(word))


def state(x):
    if x <= 0:
        raise ValueError('quotient requires a positive integer')
    while x % 2 == 0:
        x //= 2
    v = x+1
    j = 0
    while v % 2 == 0:
        v //= 2
        j += 1
    while v % 3 == 0:
        v //= 3
        j += 1
    return j, v


def rank(x):
    j, v = state(x)
    return 2**j*v


def quotient(x):
    j, v = x
    return state(3**j*v-1)


def occupation(values):
    chain = Counter()
    for a, b in zip(values, values[1:], strict=False):
        x, y = state(a), state(b)
        if x == ABSORBER:
            check(y == ABSORBER, 'absorbed literal step stays absorbed')
        elif x != y:
            check(quotient(x) == y, 'literal step projects to one Q edge')
            chain[x] += 1
    return chain


def boundary(chain):
    result = Counter()
    for x, weight in chain.items():
        result[x] += weight
        y = quotient(x)
        if y != ABSORBER:
            result[y] -= weight
    return {x: value for x, value in result.items() if value}


def loop_certificates(limit):
    for n in range(2, limit+1):
        x = n
        word = ''
        while x != 1:
            check(len(word) < 10000, 'declared source orbit resolved within safety bound')
            word += 'O' if x % 2 else 'E'
            x = step(x)
        t, q = len(word), word.count('O')
        d = F(3**q, 2**t)
        check(2**t <= 4**q*n, 'positive orbit growth bound')
        j, e = 0, F(1)
        while e > d*n:
            j += 1
            e *= F(3, 4)
        check(j <= q and 2*j < t and d < e <= d*n, 'binary loop certificate inequalities')
        for C in (0, 1, 3, 29):
            N = n+2**t*C
            M = 1+2**(2*j)*3**(q-j)*C
            w, nx = path(N, t)
            u, mx = path(M, 2*j)
            check(w == word and u == 'OE'*j, 'complete lifted parity words')
            check(0 < M < N and nx[-1] == mx[-1], 'actual lifted smaller merger')


def retained_witnesses():
    rows = json.loads((Path(__file__).parent/'assets'/'binary_witnesses.json').read_text())
    check([row['n'] for row in rows] == [27, 21351, 41919, 42111, 866751],
          'complete declared witness set')
    for row in rows:
        n, m = row['n'], row['m']
        w, u = row['forward'], row['companion']
        d, s = affine(w)
        e, f = affine(u)
        delta, beta = d/e, (s-f)/e
        check(delta < 1 and beta <= 0 and u.count('O') <= w.count('O'),
              'exact binary carry dominance')
        nw, nx = path(n, len(w))
        mw, mx = path(m, len(u))
        check(nw == w and mw == u and nx[-1] == mx[-1] == row['meeting'],
              'retained exact literal merger')
        check(m == delta*n+beta and 0 < m < n and rank(m) < rank(n),
              'retained value and canonical-rank payment')
        _, values = path(n, row['first_rank_drop'])
        check(all(rank(x) >= rank(n) for x in values[:-1]) and rank(values[-1]) < rank(n),
              'exact first forward canonical-rank decrease')
        check(len(w) > n.bit_length(), 'meeting past original bit length')
        if n != 27:
            check(len(w) < row['first_rank_drop'], 'merger before forward rank decrease')
        source = state(n)
        weight = F(1, 2**source[0]*source[1]**2)
        check(n % 3 == 0 and weight == F(2**source[0], (n+1)**2), 'original source weight')
        chain = occupation(nx)
        chain.subtract(occupation(mx))
        weighted = {x: weight*count for x, count in chain.items()}
        check(boundary(weighted) == {source: weight, state(m): -weight},
              'literal signed quotient boundary preserves original weight')
        check(sum(abs(c) for c in chain.values()) <= len(w)+len(u),
              'projected cochain clock bound')
        for C in (0, 1, 3, 1001):
            N = n+2**len(w)*C
            M = m+2**len(u)*3**(w.count('O')-u.count('O'))*C
            Nw, Nx = path(N, len(w))
            Mu, Mx = path(M, len(u))
            check(Nw == w and Mu == u and Nx[-1] == Mx[-1] and 0 < M < N,
                  'retained witness binary lifts')
        if n == 41919:
            check((delta, beta) == (F(19683, 32768), F(-26205, 32768)),
                  'specified deep binary affine family')
        if n == 866751:
            check((delta, beta) == (F(27, 64), F(-101, 64)),
                  'specified long-advantage affine family')


def first_binary_clock_27():
    # Binary eligibility gives r<t, so these lists exhaust every eligible
    # smaller source and inverse clock for t<=64, including all cycle loops.
    incoming = {}
    for m in range(1, 27):
        x = m
        k = 0
        for r in range(64):
            incoming.setdefault(x, []).append((m, r, k))
            k += x % 2
            x = step(x)
    x, q = 27, 0
    first = None
    for t in range(65):
        d = F(3**q, 2**t)
        for m, r, k in incoming.get(x, []):
            if r < t and k <= q:
                e = F(3**k, 2**r)
                if e > d and e*m <= d*27:
                    first = t
                    break
        if first is not None:
            break
        q += x % 2
        x = step(x)
    check(first == 64, 'all earlier binary carry certificates excluded for 27')
    _, values = path(27, 59)
    check(all(x >= 27 for x in values[:-1]) and values[-1] < 27,
          'first ordinary value decrease at 59 for 27')


def native_controls():
    cycles = [
        (3, -1, [5, 7, 10]),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
        (5, 1, [17, 43, 108, 54, 27, 68, 34]),
    ]
    for a, b, cycle in cycles:
        check(1 not in cycle and len(set(cycle)) == len(cycle), 'complete nonabsorbing cycle')
        weights = {x: F(1, (x+1)**2) for x in cycle}
        pushed = Counter()
        cycle_boundary = Counter()
        for x, y in zip(cycle, cycle[1:]+cycle[:1], strict=True):
            check(step(x, a, b) == y, 'every native cycle edge')
            pushed[y] += weights[x]
            cycle_boundary[x] += 1
            cycle_boundary[y] -= 1
        check(set(pushed) == set(cycle) and sum(pushed.values()) == sum(weights.values()) > 0,
              'complete native original mass retained')
        check(not any(cycle_boundary.values()), 'full-cycle occupation boundary zero')
    for a, b, residue in ((3, 1, 2), (3, -1, 1), (5, 1, 3)):
        for y in range(1, 40):
            check(((2*y-b) % a == 0) == (y % a == residue), 'literal native inverse odd guard')
    check(path(0, 1) == ('E', [0, 0]), 'nonnegative class endpoint retained')
    for C in (1, 2, 7, 101):
        check(step(2*C) == C and 0 < C < 2*C, 'positive lifts of zero endpoint')


def main():
    args = evidence_parser(__doc__).parse_args()
    limit = 200 if args.quick else 20000
    loop_certificates(limit)
    retained_witnesses()
    first_binary_clock_27()
    native_controls()
    print(f'Loop construction for starts 2..{limit}, five deep witnesses, exact 27 exclusion, four native cycles')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
