"""Exact progression certificates and the complete seven-phase envelope.

Also checks the stated binary three-letter context test without cached data.
Run from the repository root with uv run --no-sync python <this path>.
"""

from fractions import Fraction as F
from itertools import product
from collections import Counter

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
A = {'P': (1, 2, 1, 2, 2), 'Q': (1, 2, 1, 2, 1, 2, 2)}
CL = {'P': (0, 1, 2, 3, 4), 'Q': (0, 1, 5, 6, 2, 3, 4)}
N = {'P': 5, 'Q': 7}
E = {'P': 8, 'Q': 11}
C = {'P': 319, 'Q': 3767}
CERTIFICATES = {
    (8, 1): ((0, 17, 22), (1, 72, 18)),
    (8, 2): ((2, 12, 36), (2, 61, 56)),
    (9, 1): ((1, 38, 53), (2, 49, 14)),
    (9, 2): ((0, 69, 59), (1, 50, 6)),
    (10, 1): ((0, 32, 27), (0, 52, 42)),
    (10, 2): ((0, 10, 15), (0, 34, 49)),
    (11, 1): ((0, 22, 27), (0, 42, 62)),
    (11, 2): ((0, 34, 39), (3, 67, 57)),
    (12, 1): ((0, 27, 17), (4, 9, 56)),
    (12, 2): ((0, 29, 10), (1, 11, 16)),
}


def require(name, condition):
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def source(letters):
    a = sum((A[L] for L in letters), ())
    cs = []
    D = 2 ** sum(a) - 3 ** len(a)
    for s in range(len(a)):
        c = 0
        two = 1
        for j in range(len(a)):
            c += 3 ** (len(a) - 1 - j) * two
            two *= 2 ** a[(s + j) % len(a)]
        cs.append(c)
    require('positive calibration conductor', D > 0)
    return a, cs, D


def profiles():
    return [
        (r, f, 'PPQ' + 'P' * r + 'QQQ' if f == 1 else 'PPPQQ' + 'P' * r + 'Q')
        for r in range(8, 13)
        for f in (1, 2)
    ]


def progression_checks():
    count = 0
    for r, f, letters in profiles():
        a, cs, D = source(letters)
        rows = []
        for q in (1, 2, 3, 4, 8, 9, 16, 27, 2 ** (8 * r), 3 ** (5 * r)):
            residues = [0] * len(a) if q == 1 else [c * pow(D, -1, q) % q for c in cs]
            nums = [
                3 * residues[i] + 1 - 2**ai * residues[(i + 1) % len(a)]
                for i, ai in enumerate(a)
            ]
            require('integer rounding digits', all(v % q == 0 for v in nums))
            rows.append([v // q for v in nums])
        columns = list(zip(*rows))
        differences = []
        for i, j, k in CERTIFICATES[r, f]:
            require(
                'progression witness',
                all(
                    x + z == 2 * y
                    for x, y, z in zip(columns[i], columns[j], columns[k])
                ),
            )
            require(
                'constant small coordinates',
                columns[i][:8] == columns[j][:8] == columns[k][:8],
            )
            differences.append(
                tuple(y - x for x, y in zip(columns[i][-2:], columns[j][-2:]))
            )
        (u, v), (w, z) = differences
        require('two independent scale constraints', u * z - v * w != 0)
        classes = sum((CL[L] for L in letters), ())
        for cl in range(7):
            require(
                'small-row phase class',
                len({columns[i][:8] for i in range(len(a)) if classes[i] == cl}) == 1,
            )
        count += 1
    require('all ten certified profiles', count == 10)
    print('progression-certified profiles', count)


def local_envelope():
    edges = {
        (u, v, a) for L in 'PQ' for u, v, a in zip(CL[L], CL[L][1:] + CL[L][:1], A[L])
    }
    dist = [[0 if i == j else 999 for j in range(7)] for i in range(7)]
    for i, j, a in edges:
        dist[i][j] = min(dist[i][j], a - 1)
    for k in range(7):
        for i in range(7):
            for j in range(7):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    bound = max(map(max, dist))
    require('derived digit bound', bound == 4)
    patterns = [
        d
        for d in product(range(bound + 1), repeat=7)
        if min(d) == 0 and all(d[i] <= d[j] + a - 1 for i, j, a in edges)
    ]
    require('normalized native patterns', len(patterns) == 175)
    xs = []
    for _, _, letters in profiles():
        _, cs, D = source(letters)
        classes = sum((CL[L] for L in letters), ())
        xs.append(
            {
                cl: F(max(c for c, t in zip(cs, classes) if t == cl), D)
                for cl in range(7)
            }
        )
    ties = []
    count = Counter()
    for d in patterns:
        t = [2**di for di in d]
        TP = 81 * t[0] + 54 * t[1] + 72 * t[2] + 48 * t[3] + 64 * t[4]
        TQ = (
            729 * t[0]
            + 486 * t[1]
            + 648 * t[5]
            + 432 * t[6]
            + 576 * t[2]
            + 384 * t[3]
            + 512 * t[4]
        )
        K = F(139 * TP + 13 * TQ, 93312)
        r0 = F(3767 * TP - 319 * TQ, 93312)
        rho = {0: r0}
        for L in 'PQ':
            rr = r0
            for cl, a in zip(CL[L], A[L]):
                if cl in rho:
                    require('shared phase consistency', rho[cl] == rr)
                rho[cl] = rr
                rr = (3 * rr + t[cl] - K) / 2**a
            require('macro closure', rr == r0)
        ratios = [
            max((K * x[i] + rho[i]) / t[i] for i in range(7)) / max(x.values())
            for x in xs
        ]
        require('no strict target in envelope', min(ratios) >= 1)
        count['equal' if ratios[0] == 1 else 'higher'] += 1
        if ratios[0] == 1:
            ties.append(K)
    require('first-profile ties and increases', count == {'equal': 7, 'higher': 168})
    require(
        'tie witnesses',
        set(ties) == {F(1), F(9, 8), F(32, 27), F(4, 3), F(3, 2), F(27, 16), F(16, 9)},
    )
    print('native phase patterns', len(patterns), 'first-profile', dict(count))


def weights(a):
    S = 0
    out = []
    for i, ai in enumerate(a):
        out.append(3 ** (len(a) - 1 - i) * 2**S)
        S += ai
    return out


W = {L: weights(A[L]) for L in 'PQ'}
CONTEXTS = [''.join(t) for t in product('PQ', repeat=3)]


def binary_patterns(L, first, last):
    result = {}
    for rest in product((0, 1), repeat=N[L] - 1):
        d = (first,) + rest
        if any(
            a - d[i] + (d[i + 1] if i + 1 < len(d) else last) < 1
            for i, a in enumerate(A[L])
        ):
            continue
        G = sum(w * (2**di - 1) for w, di in zip(W[L], d))
        result.setdefault(G, []).append(d)
    return result


def binary_contexts():
    letters = 'PPQ' + 'P' * 8 + 'QQQ'
    _, cs, D = source(letters)
    X = F(max(cs), D)
    cuts = {}
    pos = 0
    for i, L in enumerate(letters):
        t = letters[i - 1] + L + letters[(i + 1) % len(letters)]
        cuts[t] = max(cuts.get(t, F(0)), F(cs[pos], D))
        pos += N[L]
    total = local = 0
    for bits in product((0, 1), repeat=4):
        f = dict(zip(('PP', 'PQ', 'QP', 'QQ'), bits))
        choices = {t: binary_patterns(t[1], f[t[:2]], f[t[1:]]) for t in CONTEXTS}
        qpair = {}
        for p in choices['PQQ']:
            for q in choices['QQP']:
                qpair.setdefault(2048 * p + 2187 * q, []).append((p, q))
        for ppp, qqq, ppq, qpp in product(
            choices['PPP'], choices['QQQ'], choices['PPQ'], choices['QPP']
        ):
            qpq = ppq + qpp - ppp
            if qpq not in choices['QPQ']:
                continue
            rhs = 35928 * ppp + 4235 * qqq - 17496 * ppq - 18432 * qpp
            for pqq, qqp in qpair.get(rhs, ()):
                pqp = pqq + qqp - qqq
                if pqp not in choices['PQP']:
                    continue
                G = dict(
                    PPP=ppp,
                    QQQ=qqq,
                    PPQ=ppq,
                    QPP=qpp,
                    QPQ=qpq,
                    PQQ=pqq,
                    QQP=qqp,
                    PQP=pqp,
                )
                lam = F(1807, 93312) * (
                    F(ppq, 256)
                    + F(243 * ppp, 3328)
                    + F(pqq, 2187)
                    + F(2048 * qqq, 303993)
                )
                K = 1 + lam
                rho = {
                    'PP': (ppp - 319 * lam) / 13,
                    'QQ': (3767 * lam - qqq) / 139,
                    'PQ': F(ppq, 256) + F(243 * ppp, 3328) - 319 * lam / 13,
                    'QP': -319 * lam / 13 + F(256 * ppp, 3159) - F(qpp, 243),
                }
                require(
                    'all context equations',
                    all(
                        G[t]
                        == lam * C[t[1]]
                        + 2 ** E[t[1]] * rho[t[1:]]
                        - 3 ** N[t[1]] * rho[t[:2]]
                        for t in CONTEXTS
                    ),
                )
                worst = F(0)
                for t, x in cuts.items():
                    best = None
                    for d in choices[t][G[t]]:
                        U = -K * x - rho[t[:2]]
                        peak = F(0)
                        for a, di in zip(A[t[1]], d):
                            peak = max(peak, -U / 2**di)
                            U = (3 * U - 2**di) / 2**a
                        best = peak if best is None else min(best, peak)
                    worst = max(worst, best)
                require('binary context no strict height', worst >= X)
                local += all(
                    len({G[t] for t in CONTEXTS if t[1] == L}) == 1 for L in 'PQ'
                )
                total += 1
    require('binary context domain', total == 7182 and local == 972)
    print(
        'binary context load vectors',
        total,
        'letter-local',
        local,
        'contextual',
        total - local,
    )


def rank(rows):
    a = [list(map(F, row)) for row in rows]
    pivot = 0
    for column in range(len(a[0])):
        index = next((i for i in range(pivot, len(a)) if a[i][column]), None)
        if index is None:
            continue
        a[pivot], a[index] = a[index], a[pivot]
        scale = a[pivot][column]
        a[pivot] = [x / scale for x in a[pivot]]
        for i in range(pivot + 1, len(a)):
            scale = a[i][column]
            if scale:
                a[i] = [x - scale * y for x, y in zip(a[i], a[pivot])]
        pivot += 1
    return pivot


def repaired_spans():
    """Exact residual dimensions, not absence of a strict target."""
    a, cs, D = source('PPQ' + 'P' * 8 + 'QQQ')
    for kind in ('near', 'mixed'):
        high = [2**64, 3**40]
        high += (
            [2**63, 2**65, 3**39, 3**41]
            if kind == 'near'
            else [2**64 * 3**40, 3 * 2**64, 2 * 3**40]
        )
        rows = []
        for q in [1, 2, 3, 4, 8, 9, 16, 27] + high:
            rr = [0] * len(a) if q == 1 else [c * pow(D, -1, q) % q for c in cs]
            rows.append(
                [
                    (3 * rr[i] + 1 - 2**ai * rr[(i + 1) % len(a)]) // q
                    for i, ai in enumerate(a)
                ]
            )
        cols = list(zip(*rows))
        initial = rank(cols)
        if kind == 'mixed':
            require(
                'mixed progression',
                all(x + z == 2 * y for x, y, z in zip(cols[52], cols[37], cols[57])),
            )
            diff = tuple(y - x for x, y in zip(cols[52], cols[37]))
            require('mixed constraint', diff == (0,) * 10 + (1, 1, 0))
            cols = [c[:10] + (c[10] - c[11], c[12]) for c in cols]
        final = rank(cols)
        keys = list(dict.fromkeys(cols))
        types = {c: i for i, c in enumerate(keys)}
        phases = [types[c] for c in cols]
        n = len(keys)
        dist = [[0 if i == j else 999 for j in range(n)] for i in range(n)]
        for i, ai in enumerate(a):
            s, t = phases[i], phases[(i + 1) % len(a)]
            dist[s][t] = min(dist[s][t], ai - 1)
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
        result = (initial, final, n, max(map(max, dist)))
        expected = (13, 13, 75, 41) if kind == 'near' else (12, 11, 72, 31)
        require('retained residual span bounds', result == expected)
        print(kind, 'rank before/after, phase classes, digit bound', result)


def main():
    evidence_parser(__doc__).parse_args()
    progression_checks()
    local_envelope()
    binary_contexts()
    repaired_spans()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
