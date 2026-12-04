"""Check phase-weighted relations and charged row and column transport.

Exact domain: the same sources 27 and 31 at H=22,55,100,200 and k=20;
23 row updates including H=12,22,55 translated all-odd sources and both
control maps; seven column extensions. The source-six price counterexample
is checked exactly in its one-dimensional lattice. Saturation uses a
unimodular Hermite transform; LLL and exact weighted median/nearest-plane
passes choose representatives without claiming optimality. Integer/Fraction
arithmetic and python-flint only, normally under one minute. JSON outputs
are diagnostics, never required input. The all-source supplier is not checked.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction as F
from functools import reduce
from math import gcd
from pathlib import Path

from flint import fmpz_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parent / 'output'
FAMILIES = [(9, 8, (5, 7)), (243, 128, (287, 251)), (2187, 2048, (2363, 2491))]


def check(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)


def primitive(a):
    g = reduce(gcd, a, 0)
    if not g:
        return a
    if next(v for v in a if v) < 0:
        g = -g
    return [v // g for v in a]


def kernel_rows(rows, saturated=False):
    mat = fmpz_mat(rows)
    M, n = (mat.nrows(), mat.ncols())
    if saturated:
        H, U = mat.transpose().hnf(transform=True)
        out = [
            [int(U[i, j]) for j in range(n)]
            for i in range(n)
            if all(H[i, j] == 0 for j in range(M))
        ]
    else:
        X, d = mat.nullspace()
        out = [primitive([int(X[i, j]) for i in range(n)]) for j in range(d)]
    for f in out:
        check(
            'all((sum((a * b for a, b in zip(r, f))) == 0 for r in rows))',
            all(sum((a * b for a, b in zip(r, f))) == 0 for r in rows),
        )
    return out


def reduce_coset(f, zrows, weights, limit=20):

    def norm(a):
        return sum((w * abs(x) for w, x in zip(weights, a)))

    current = norm(f)
    changes = 0
    for sweep in range(limit):
        changed = False
        for z in zrows:
            entries = sorted(
                ((F(-a, b), w * abs(b)) for a, b, w in zip(f, z, weights) if b)
            )
            total = sum((w for _, w in entries))
            cum = 0
            for median, w in entries:
                cum += w
                if 2 * cum >= total:
                    break
            lo = median.numerator // median.denominator
            candidates = [
                f,
                [a + lo * b for a, b in zip(f, z)],
                [a + (lo + 1) * b for a, b in zip(f, z)],
            ]
            best = min(candidates, key=norm)
            new = norm(best)
            if new < current:
                changed = True
                changes += 1
                f = best
                current = new
        if not changed:
            break
    return (f, current, changes)


def orbit(m, H, p=3, c=1):
    xs = [m]
    os = [0]
    bs = [0]
    for i in range(H):
        e = xs[-1] % 2
        xs.append((p * xs[-1] + c) // 2 if e else xs[-1] // 2)
        os.append(os[-1] + e)
        bs.append(2 ** (i + 1) * xs[-1] - p ** os[-1] * m)
    return (xs, os, bs)


def case(m, k, M, h, p=3, c=1, retain=False):
    H = k + M + h
    xs, os, bs = orbit(m, H, p, c)
    ss = [
        max(os[k + i + j] - os[k + j] - os[k + i] + os[k] for i in range(M + 1))
        for j in range(h + 1)
    ]
    w = [
        [
            p ** (ss[j] + os[k + i] - os[k] - os[k + i + j] + os[k + j])
            for j in range(h + 1)
        ]
        for i in range(M + 1)
    ]
    carries = [
        [c * (xs[k + i + j] % 2) * w[i + 1][j] for j in range(h + 1)] for i in range(M)
    ]
    for i in range(M):
        for j in range(h + 1):
            check(
                '2 * w[i + 1][j] * xs[k + i + j + 1] == p ** (xs[k + i] % 2) * w[i][j] * xs[k + i + j] + carries[i][j]',
                2 * w[i + 1][j] * xs[k + i + j + 1]
                == p ** (xs[k + i] % 2) * w[i][j] * xs[k + i + j] + carries[i][j],
            )
    ker = kernel_rows(carries, saturated=True)
    red = fmpz_mat(ker).lll()
    out = []
    for z in range(red.nrows()):
        f = [int(red[z, j]) for j in range(h + 1)]
        W = [
            sum(f[j] * w[i][j] * xs[k + i + j] for j in range(h + 1))
            for i in range(M + 1)
        ]
        check(
            'all((2 * W[i + 1] == p ** (xs[k + i] % 2) * W[i] for i in range(M)))',
            all(2 * W[i + 1] == p ** (xs[k + i] % 2) * W[i] for i in range(M)),
        )
        check('W[0] % 2 ** M == 0', W[0] % 2**M == 0)
        norm = sum(abs(f[j]) * w[0][j] * xs[k + j] for j in range(h + 1))
        check('norm >= abs(W[0])', norm >= abs(W[0]))
        aa = sum(f[j] * w[0][j] * p ** os[k + j] * 2 ** (h - j) for j in range(h + 1))
        bb = sum(f[j] * w[0][j] * bs[k + j] * 2 ** (h - j) for j in range(h + 1))
        check('aa * m + bb == 2 ** (k + h) * W[0]', aa * m + bb == 2 ** (k + h) * W[0])
        row = {
            'l1': sum(map(abs, f)),
            'norm': norm,
            'W0': W[0],
            'W_M': W[-1],
            'source_pair': [aa, bb],
            'source_content': gcd(aa, bb),
            'f': f,
        }
        if retain:
            row['values'] = W
        out.append(row)
    short = [r for r in out if r['norm'] < 2**M]
    check("all((r['W0'] == 0 for r in short))", all(r['W0'] == 0 for r in short))
    useful = [r for r in out if r['W0']]
    rec = {
        'm': m,
        'k': k,
        'M': M,
        'h': h,
        'H': H,
        'p': p,
        'c': c,
        's': ss,
        'nullity': len(ker),
        'rows': out,
        'short': len(short),
        'nonzero': len(useful),
        'max_s': max(ss),
        'min_nonzero_norm': min((r['norm'] for r in useful), default=None),
    }
    print(
        'covariant',
        m,
        k,
        M,
        h,
        p,
        c,
        'nullity',
        len(ker),
        'short_zero',
        len(short),
        'nonzero',
        len(useful),
        'max_s',
        max(ss),
        'min_nonzero_norm',
        rec['min_nonzero_norm'],
        flush=True,
    )
    return rec


def naive_failure(m, H):
    xs, os, bs = orbit(m, H)
    for M in range(1, min(10, H // 2) + 1):
        h = min(2 * M, H - M)
        carries = [[xs[i + j] % 2 for j in range(h + 1)] for i in range(M)]
        for f in kernel_rows(carries):
            V0 = sum(f[j] * xs[j] for j in range(h + 1))
            V1 = sum(f[j] * xs[1 + j] for j in range(h + 1))
            defect = 2 * V1 - 3 ** (xs[0] % 2) * V0
            if defect:
                expected = sum(
                    f[j] * (3 ** (xs[j] % 2) - 3 ** (xs[0] % 2)) * xs[j]
                    for j in range(h + 1)
                )
                check('defect == expected', defect == expected)
                return {
                    'm': m,
                    'M': M,
                    'h': h,
                    'f': f,
                    'xs': xs[: h + 2],
                    'V0': V0,
                    'V1': V1,
                    'defect': defect,
                }
    return None


def check_covariance():
    cases = []
    for m in (27, 31):
        cases += [
            case(m, 0, 8, 14, retain=True),
            case(m, 0, 22, 33, retain=True),
            case(m, 0, 40, 60),
            case(m, 0, 80, 120),
            case(m, 20, 14, 21),
        ]
    for H in (12, 22, 55):
        cases.append(case(2**H - 1, 0, H // 3, H - H // 3))
    for m, p, c in ((5, 3, -1), (17, 3, -1), (13, 5, 1), (17, 5, 1)):
        cases.append(case(m, 0, 16, 24, p, c))
    failures = [naive_failure(m, 55) for m in (27, 31)]
    check('all(failures)', all(failures))
    print('naive failures', failures, flush=True)
    (HERE / 'covariant_rows.json').write_text(
        json.dumps({'cases': cases, 'naive_failures': failures}, indent=2)
    )


def data(m, M, h, p=3, c=1):
    xs, os, bs = orbit(m, M + h + 1, p, c)
    ss = [max(os[i + j] - os[j] - os[i] for i in range(M + 1)) for j in range(h + 1)]
    rows = [
        [
            c * (xs[i + j] % 2) * p ** (ss[j] + os[i + 1] - os[i + j + 1] + os[j])
            for j in range(h + 1)
        ]
        for i in range(M)
    ]
    b = [p ** ss[j] * xs[j] for j in range(h + 1)]
    return (xs, os, ss, rows, b)


def split(rows, b):
    K = fmpz_mat(kernel_rows(rows, saturated=True))
    if not K.nrows():
        return (0, None, [])
    values = fmpz_mat(
        [[sum(int(K[i, j]) * b[j] for j in range(K.ncols()))] for i in range(K.nrows())]
    )
    H, U = values.hnf(transform=True)
    R = U * K
    g = int(H[0, 0])
    if not g:
        return (
            0,
            None,
            [[int(R[i, j]) for j in range(R.ncols())] for i in range(R.nrows())],
        )
    q = [int(R[0, j]) for j in range(R.ncols())]
    Z = [[int(R[i, j]) for j in range(R.ncols())] for i in range(1, R.nrows())]
    check(
        'sum((a * w for a, w in zip(q, b))) == g',
        sum((a * w for a, w in zip(q, b))) == g,
    )
    return (g, q, Z)


def image(rows, b):
    return split(rows, b)[0]


def transition(m, M, h, p=3, c=1):
    xs, os, s, E, b = data(m, M, h, p, c)
    _, _, sp, Ep, bp = data(m, M + 1, h, p, c)
    dd = [p ** (sp[j] - s[j]) for j in range(h + 1)]
    check('all((v in (1, p) for v in dd))', all(v in (1, p) for v in dd))
    check(
        'Ep[:-1] == [[v * dd[j] for j, v in enumerate(row)] for row in E]',
        Ep[:-1] == [[v * dd[j] for j, v in enumerate(row)] for row in E],
    )
    check('bp == [v * d for v, d in zip(b, dd)]', bp == [v * d for v, d in zip(b, dd)])
    old = image(E, b)
    g, q, Z = split(Ep[:-1], bp)
    actual = image(Ep, bp)
    if not old:
        check('not g and (not actual)', not g and (not actual))
        return {'m': m, 'M': M, 'h': h, 'old': 0, 'new': 0, 'phase': dd}
    check('g in (old, p * old)', g in (old, p * old))
    ell = Ep[-1]
    r = sum((a * v for a, v in zip(q, ell)))
    ds = [sum((a * v for a, v in zip(z, ell))) for z in Z]
    d = gcd(*ds) if ds else 0
    predicted = g * d // gcd(d, r) if d else g if not r else 0
    check('actual == predicted', actual == predicted)
    check(
        '(r - p ** os[M] * (g // 2 ** M)) % 2 == 0',
        (r - p ** os[M] * (g // 2**M)) % 2 == 0,
    )
    check('all((v % 2 == 0 for v in ds))', all(v % 2 == 0 for v in ds))
    return {
        'm': m,
        'M': M,
        'h': h,
        'old': old,
        'phase_old': g,
        'r': r,
        'd': d,
        'new': actual,
        'phase': dd,
    }


def cost_one_zero(rows, b):
    g, q, Z = split(rows, b)
    if not g or len(Z) > 1:
        return None
    f, cost, _ = (
        reduce_coset(q, Z, b) if Z else (q, sum((w * abs(a) for a, w in zip(q, b))), 0)
    )
    return {'g': g, 'cost': cost, 'q': f, 'zero': Z}


def column_extension(m, M, h):
    xs, os, s, E, b = data(m, M, h)
    old_E = [r[:-1] for r in E]
    old_g = image(old_E, b[:-1])
    t, q, Z = split(E, [0] * h + [1])
    new_g = image(E, b)
    if not t:
        check('new_g == old_g', new_g == old_g)
        return {'m': m, 'M': M, 'new_h': h, 'old_g': old_g, 'new_g': new_g, 't': 0}
    if Z:
        scaled = fmpz_mat([[v * b[j] for j, v in enumerate(z)] for z in Z]).lll()
        Z = [
            [int(scaled[i, j]) // b[j] for j in range(h + 1)]
            for i in range(scaled.nrows())
        ]
        orth = []
        lengths = []
        for z in Z:
            v = [F(a * w) for a, w in zip(z, b)]
            for star, length in zip(orth, lengths):
                mu = sum((a * w for a, w in zip(v, star))) / length
                v = [a - mu * w for a, w in zip(v, star)]
            orth.append(v)
            lengths.append(sum(a * a for a in v))
        for z, star, length in reversed(list(zip(Z, orth, lengths))):
            mu = sum((F(a * w) * v for a, w, v in zip(q, b, star))) / length
            rounded = (2 * mu.numerator + mu.denominator) // (2 * mu.denominator)
            q = [a - rounded * v for a, v in zip(q, z)]
        q, cost, _ = reduce_coset(q, Z, b)
    else:
        cost = sum((abs(v) * w for v, w in zip(q, b)))
    r = sum((v * w for v, w in zip(q, b)))
    check(
        'q[-1] == t and new_g == gcd(old_g, r)', q[-1] == t and new_g == gcd(old_g, r)
    )
    bs = [2**j * xs[j] - 3 ** os[j] * m for j in range(h + 1)]
    aa = sum(q[j] * 3 ** (s[j] + os[j]) * 2 ** (h - j) for j in range(h + 1))
    bb = sum(q[j] * 3 ** s[j] * bs[j] * 2 ** (h - j) for j in range(h + 1))
    check('aa * m + bb == 2 ** h * r', aa * m + bb == 2**h * r)
    return {
        'm': m,
        'M': M,
        'new_h': h,
        'old_g': old_g,
        'new_g': new_g,
        't': t,
        'r': r,
        'row': q,
        'cost': cost,
        'terminal_price': t * b[-1],
        'source_pair': [aa, bb],
        'source_content': gcd(aa, bb),
    }


def check_transport():
    out = {'updates': [], 'columns': [], 'cost_counterexample': None}
    for m, p, c in ((27, 3, 1), (31, 3, 1), (5, 3, -1), (13, 5, 1)):
        h = 33 if m in (27, 31) else 12
        for M in (20, 21, 22, 23, 24, 30, 40) if h == 33 else (4, 8, 12):
            rec = transition(m, M, h, p, c)
            out['updates'].append(rec)
            print({k: v for k, v in rec.items() if k != 'phase'}, flush=True)
    for H in (12, 22, 55):
        out['updates'].append(transition(2**H - 1, H // 3, H - H // 3 - 1))
    for m, M, h in (
        (6, 2, 2),
        (27, 8, 14),
        (31, 8, 14),
        (27, 22, 33),
        (31, 22, 33),
        (27, 40, 60),
        (31, 40, 60),
    ):
        rec = column_extension(m, M, h)
        out['columns'].append(rec)
        print(
            'column',
            {k: v for k, v in rec.items() if k not in ('row', 'source_pair')},
            flush=True,
        )
    for m in range(1, 4096):
        a = data(m, 1, 2)
        b = data(m, 2, 2)
        if a[2] != b[2]:
            continue
        ca = cost_one_zero(a[3], a[4])
        cb = cost_one_zero(b[3], b[4])
        if ca and cb and (cb['g'] == 2 * ca['g']) and (cb['cost'] > 2 * ca['cost']):
            out['cost_counterexample'] = {
                'm': m,
                'old': ca,
                'new': cb,
                's': a[2],
                'E_old': a[3],
                'E_new': b[3],
                'weights': a[4],
                'xs': b[0],
                'ratio': str(F(cb['cost'], 2 * ca['cost'])),
            }
            print('cost counterexample', out['cost_counterexample'], flush=True)
            break
    (HERE / 'quotient_transport.json').write_text(json.dumps(out, indent=2))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    HERE.mkdir(exist_ok=True)
    check_covariance()
    check_transport()
    old = data(6, 1, 2)
    new = data(6, 2, 2)
    check('unchanged source-six phases', old[2] == new[2] == [0, 1, 1])
    check('exact source-six old matrix', old[3] == [[0, 1, 1]])
    check('exact source-six new matrix', new[3] == [[0, 1, 1], [1, 1, 0]])
    check(
        'old exact minimum generator price', cost_one_zero(old[3], old[4])['cost'] == 6
    )
    check(
        'new exact minimum generator price', cost_one_zero(new[3], new[4])['cost'] == 30
    )
    check('terminal value cannot be omitted', 6 - 9 + 15 == 12 and (6 - 9) % 4 != 0)
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
