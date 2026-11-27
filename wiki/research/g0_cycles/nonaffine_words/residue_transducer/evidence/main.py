"""Exact author evidence for L2791-L2797 and their scoped failure witnesses.

Run from the repository root: uv run --no-sync python -O <this path>.
Only standard-library exact arithmetic and tools.Checker are used. The default
run re-enumerates the nine declared drift cells; --quick checks their retained
fixed inputs but omits the complete cells. No finite test proves coverage.
"""

import json
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser
from util.model import (
    F,
    conductor,
    drift,
    gauge,
    lowbit,
    normalize,
    numerator,
    prefixes,
    primitive,
    require,
    solve,
    upper_words,
    values,
    verify,
)

ASSETS = Path(__file__).parent / 'assets'
HIGH = (1, 1, 1, 1, 3, 1, 1, 1, 1, 2, 2, 4, 1, 2, 1, 2, 2)
LOW = (1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5)


def load(name):
    return json.loads((ASSETS / name).read_text())


def certificates(check):
    count = 0
    for filename, normalized in (('residue.json', False), ('canonical.json', True)):
        for name, record in load(filename).items():
            verify(record, normalized=normalized)
            count += 1
            bad = dict(record, defect=list(record['defect']))
            bad['defect'][0] += 1
            rejected = False
            try:
                verify(bad, normalized=normalized)
            except ValueError:
                rejected = True
            check.check(filename + ' ' + name + ': mutation rejected', rejected)
            w, f = tuple(record['source']), tuple(record['target'])
            for j in range(len(f)):
                verify(
                    normalize(w, f[j:] + f[:j], record['m'], record['d']),
                    normalized=True,
                )
    check.check('six original and nine canonical certificates', count == 15)
    records = load('integer_graph.json')
    count = 0
    for name, rows in records.items():
        if name == 'multilap':
            continue
        for record in rows:
            verify(record, normalized=True)
            count += 1
    check.check('five rank-decreasing integer graph witnesses', count == 5)
    r = records['multilap']
    X = values(tuple(r['source']), 3, r['forcing'])
    Y = values(tuple(r['target']), 3, r['forcing'])
    V, pp, offsets = r['V'], r['P_target'], r['defect']
    _, P, clock, Z = gauge(tuple(r['source']), 3, r['forcing'])
    for j in range(6):
        n = (j + 1) % 6
        require(
            lowbit(V[j]) == pp[j] and V[j] == pp[j] * Y[j], 'multiple-lap coordinates'
        )
        require(
            F(V[j], clock[j % 3].bit_length() - 1, 3, r['forcing']) == V[n],
            'multiple-lap edge',
        )
        require(offsets[j] == Z[j % 3] - 2 * V[j], 'multiple-lap inverse')
        require(
            r['forcing'] * P[j % 3] + 3 * offsets[j] - clock[j % 3] * offsets[n]
            == 2 * r['forcing'] * pp[j],
            'multiple-lap forcing',
        )
    check.check(
        'two laps lower maximum but raise original period',
        max(Y) < max(X)
        and len(primitive(tuple(r['target']))) == 6
        and len(X) == 3
        and len(set(map(tuple, r['states']))) == 6
        and V[0] != V[3],
    )


def branch_trace(x, word, m=3, d=1):
    out = [x]
    for e in word:
        z = m * out[-1] + d
        require(z % 2**e == 0 and (z // 2**e) % 2, 'exact branch valuation')
        out.append(z // 2**e)
    return out


def order_controls(check):
    cases = (
        (161, 155, (2, 2, 1, 2, 1)),
        (165, 161, (4, 1, 1, 1, 1)),
        (10901, 8747, (6, 1, 1, 1, 1, 1, 1, 1)),
        (10909, 8741, (3, 1, 2, 1, 2, 1, 2, 1)),
        (257, 263, (2, 2, 2, 3, 2, 1, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1)),
    )
    for x, y, w in cases:
        S = prefixes(w)
        trace = branch_trace(x, w)
        check.check(
            'upper-section actual unit trace ' + str(x),
            trace[-1] == y
            and min(trace) > 1
            and all(
                S(j) >= (sum(w) * j + len(w) - 1) // len(w) for j in range(len(w) + 1)
            ),
        )
    check.check('anchored nonexpansion false', 161 - 155 > 165 - 161)
    check.check('anchored order false', 10901 < 10909 and 8747 > 8741)
    for x, expected in ((112, (88, 68, 104)), (114, (86, 65, 98))):
        for c, y in zip((2, 2, 1), expected):
            x = F(x, c)
            require(x == y, 'unanchored order trace')
    count = 0
    for m, d in ((3, 1), (3, -1), (5, 1), (3, 5)):
        for x in range(1, 1025):
            for c, e in ((1, 2), (1, 3), (2, 3)):
                require(
                    F(F(x, c, m, d), e, m, d) == F(F(x, e, m, d), c, m, d),
                    'clock commutation',
                )
                u, v = F(x, c, m, d), F(x, e, m, d)
                require(u / lowbit(u) == v / lowbit(v), 'clock preserves odd part')
                count += 1
    for x in (-1, -5, -7, -17, -25, -37, -55, -41, -61, -91):
        for c, e in ((1, 2), (1, 3), (2, 3)):
            require(F(F(x, c), e) == F(F(x, e), c), 'negative-unit clock')
            count += 1
    check.check('12288 positive and 30 negative exact clock pairs', count == 12318)


def drift_cells(check, quick):
    for cell in load('drift.json'):
        k, a = cell['counts']
        m, d, D = cell['m'], cell['d'], cell['D']
        for record in cell['integer_fixed_points']:
            w = tuple(record['word'])
            r, y, J = drift(w, m, d)
            check.check(
                'retained fixed branch ' + str((m, d, record['anchor'])),
                (r, J) == (record['r'], record['J'])
                and J == D * record['translate']
                and record['translate'] >= 0
                and values(w, m, d)[0] == record['anchor']
                and record['anchor'] == r + 2 ** (a + 1) * record['translate'],
            )
        if quick:
            continue
        signs, low, high, count, fixed = [0, 0, 0], None, None, 0, []
        for w in upper_words(k, a):
            r, y, J = drift(w, m, d)
            signs[0 if J < 0 else 1 if J == 0 else 2] += 1
            low, high = (
                J if low is None else min(low, J),
                J if high is None else max(high, J),
            )
            count += 1
            if J % D == 0 and J // D >= 0:
                x = r + 2 ** (a + 1) * (J // D)
                require(values(w, m, d)[0] == x, 'drift gives whole fixed point')
                fixed.append((w, x, r, J, J // D))
        expected = [
            (tuple(t['word']), t['anchor'], t['r'], t['J'], t['translate'])
            for t in cell['integer_fixed_points']
        ]
        check.check(
            'complete drift cell ' + str((k, a, m, d)),
            count == cell['branches']
            and signs == cell['drift_signs']
            and [low, high] == cell['range']
            and fixed == expected,
        )


def crossings(word, carries):
    n, a, H = len(word), sum(word), prefixes(word)
    rho = Q(3**a, 2**n)

    def geom(lo, hi):
        return rho**lo * (rho ** (hi - lo + 1) - 1) / (rho - 1) if hi >= lo else Q(0)

    out = []
    for j in range(n):
        k, E = j - carries[j], Q(0)
        for r in range(n):
            s = r - carries[r]
            pos = geom((j - r) // n + 1, (k - s - 1) // n)
            neg = geom((k - s) // n + 1, (j - r - 1) // n)
            E += (pos - neg) * Q(2) ** (k - s - 1) * Q(3) ** (H(s) - H(k))
        out.append(E)
    return out


def dual_certificates(check):
    for name, rec in load('dual.json').items():
        w, f = tuple(rec['dual_source']), tuple(rec['dual_target'])
        n, a, c = len(w), sum(w), rec['carry']
        S, H, beta = prefixes(w), prefixes(f), tuple(map(Q, rec['beta']))
        D = abs(conductor(w, 2, 3))
        X, Y = values(w, 2, base=3), values(f, 2, base=3)
        U, V = tuple(-(z + 1) / 2 for z in X), tuple(-(z + 1) / 2 for z in Y)
        original = tuple(rec['w'])
        bits = tuple(bit for e in original for bit in (1,) + (0,) * (e - 1))
        require(
            w == bits[::-1] and U[0] == values(original)[0], 'dual source dictionary'
        )
        x, shortcut = U[0], []
        for bit in bits:
            shortcut.append(x)
            require(
                x.numerator % 2 == bit and x.denominator % 2, 'source shortcut parity'
            )
            x = (3 * x + 1) / 2 if bit else x / 2
        require(
            x == U[0] and all(U[j] == shortcut[-j % n] for j in range(n)),
            'reversed source phases',
        )
        for j, bit in enumerate(f):
            next_value = V[(j + 1) % n]
            require(
                next_value.denominator % 2 and next_value.numerator % 2 == bit,
                'target shortcut parity',
            )
            require(
                (3 * next_value + 1) / 2 == V[j] if bit else next_value / 2 == V[j],
                'decoded literal target edge',
            )
        E = crossings(f, c)
        require(
            set(f) <= {0, 1} and len(f) == n and sum(f) == a, 'dual alphabet and counts'
        )
        require(len({(j - c[j]) % n for j in range(n)}) == n, 'dual labels')
        require(
            min(beta) >= 0
            and max(beta) > 0
            and all(gcd(b.denominator, D) == 1 for b in beta),
            'dual coefficients',
        )
        rank = {x: j for j, x in enumerate(sorted(set(U), reverse=True))}
        guards = []
        for j in range(n):
            raw = [b * Q(3) ** S(j - t) for t, b in enumerate(beta)]
            Z = sum(raw)
            require(Z == Q(2) ** c[j] * Q(3) ** H(j - c[j]), 'dual forward')
            require(
                Z / Q(3) ** S(j) == Q(2) ** c[j] * Q(3) ** (H(j - c[j]) - S(j)),
                'dual inverse decoration',
            )
            bar = sum(z * X[(j - t) % n] for t, z in enumerate(raw)) / Z
            require(Y[(j - c[j]) % n] == bar + E[j], 'dual exact crossing')
            deficit = (
                sum(z * (3 * rank[U[(j - t) % n]] // 2) for t, z in enumerate(raw)) / Z
            )
            guards.append(-E[j] / 2 - deficit)
        lam = sum(b * Q(2) ** (-t) for t, b in enumerate(beta))

        def mod(x):
            return x.numerator * pow(x.denominator, -1, D) % D

        require(
            mod(Q(numerator(f, 2, 3)) - lam * numerator(w, 2, 3)) == 0,
            'dual whole conductor',
        )
        require(
            U[0].denominator % V[0].denominator == 0,
            'dual target denominator divides source',
        )
        check.check('dual certificate ' + name, min(U) > 0 and min(V) > 0)
        if name == 'binary8':
            check.check('binary refined dual guard', 0 < max(guards) < Q(1, 2))
        elif name == 'forcing5_pair':
            check.check('period-17 dual guard fails', max(guards) > 363)
        else:
            check.check(
                'prime-source dual rank and conductor',
                max(guards) < -6 and V[0].denominator == 13 and len(set(V)) == 8,
            )


def algebra_controls(check):
    w = (1, 1, 1, 1, 1, 1, 5, 2)
    S, D, C, k, a = prefixes(w), conductor(w), numerator(w), len(w), sum(w)
    matrix = [[Q(2) ** S(j - t) for t in range(k)] for j in range(k)]
    sigma = (3, 4, 1, 7, 2, 6, 5, 0)
    rhs = [Q(3) ** (j - sigma[j]) * Q(2) ** S(sigma[j]) for j in range(k)]
    beta, det = solve(matrix, rhs)
    require(
        all(sum(x * b for x, b in zip(row, beta)) == z for row, z in zip(matrix, rhs)),
        'matrix solution',
    )
    for t in range(k):
        tail = sum(3 ** (k - 1 - j) * 2 ** S(j) for j in range(k - t, k))
        require(
            sum(3 ** (k - 1 - j) * matrix[j][t] for j in range(k))
            == Q(1, 3**t) * (C - Q(D * tail, 2**a)),
            'local image row',
        )
    check.check(
        'local converse needs determinant hypothesis',
        D == 1631
        and gcd(D, C) == 7
        and det == Q(-78344287, 1073741824)
        and any(b.denominator % 7 == 0 for b in beta)
        and min(beta) < 0,
    )
    x, y = values((1, 1, 3))[0], values((7,))[0]
    check.check(
        'degree-three prime-power counterexample',
        x == Q(19, 5)
        and y == Q(1, 125)
        and (x / 19) ** 3 == y
        and gcd(2**16 - 1, 3**16 - 1) == 85 < y.denominator,
    )
    X, Y = values(HIGH), values((1, 1, 3))
    labels = tuple(min(j, 2) for j in range(17))
    states = []
    for x, j in zip(X, labels):
        h = next(h for h in range(4) if (2**h * Y[j] - x).denominator == 1)
        b = 2**h * Y[j] - x
        require(
            (x + b) / 2**h == Y[j] and 2**h * Y[j] - b == x, 'changed-count inverse'
        )
        states.append((h, int(b)))
    check.check(
        'changed-count affine dictionary',
        states[0] == (3, -39)
        and X[0].denominator == Y[0].denominator == 5
        and len(primitive(HIGH)) == 17,
    )
    X, Y = values(HIGH, 3, 5), values(LOW, 3, 5)
    order = sorted(range(17), key=lambda j: X[j])
    check.check(
        'no monotone assignment between the period-17 pair',
        all(
            not all(
                (Y[s:] + Y[:s])[i] < (Y[s:] + Y[:s])[j]
                for i, j in zip(order, order[1:])
            )
            for s in range(17)
        ),
    )
    require(len({int(x) % 128 for x in X}) == 17, 'lookup residues distinct')
    lookup = {int(x) % 128: y for x, y in zip(X, Y)}
    require(
        all(lookup[int(X[(j + 1) % 17]) % 128] == Y[(j + 1) % 17] for j in range(17)),
        'literal lookup commutes',
    )
    check.check(
        'lookup is a valid target-dependent map', len(set(lookup.values())) == 17
    )
    for w in ((3,), LOW, (1, 1, 3), (1, 2, 2), HIGH, (2,)):
        X = tuple(map(int, values(w, 3, 5)))
        hits = []
        for h in range(1, max(X).bit_length() + 1):
            q = 2**h
            images = (
                tuple((x % q) + q * (x // (2 * q)) for x in X),
                tuple(x & ~q for x in X),
                tuple(x ^ q for x in X),
                tuple(2 * (x // (2 * q)) + 1 for x in X),
                tuple(x % q for x in X),
            )
            for Y in images:
                if len(set(Y)) <= 1 or min(Y) <= 0 or any(y % 2 == 0 for y in Y):
                    continue
                if all(
                    (3 * y + 5) / lowbit(3 * y + 5) == Y[(j + 1) % len(Y)]
                    for j, y in enumerate(Y)
                ) and (len(set(Y)), max(Y)) < (len(X), max(X)):
                    hits.append(Y)
        check.check(
            'five digit families on forcing-five cycle ' + str(min(X)), not hits
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    certificates(check)
    order_controls(check)
    drift_cells(check, args.quick)
    dual_certificates(check)
    algebra_controls(check)
    if args.quick:
        print(
            'QUICK: complete drift-cell enumeration omitted; every retained witness checked'
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
