"""Replay L3899's maximal-degree image, metric and shadow comparisons.

Exact integer/rational decisions; logarithms only describe results.
Default: 2040 exhaustive L1 minima, 265 complete-map comparisons,
398 nonproportional shadow pairs, 29 larger/control fixtures, and
384 cross-precision tests of the cofinal argument.
Expected runtime: a few seconds. No all-H1 shadow-height estimate is checked.
From the repository root: uv run --no-sync python -O <this path>.
"""

from __future__ import annotations

import contextlib
import io
import json
import random
import sys
from fractions import Fraction as F
from math import log2
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
UTIL = (
    ROOT
    / 'wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/evidence/util'
)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(UTIL))

from common import CHECKER, alternating_word, c, critical_entropic, paired_word, require
from rectangle import rectangle

from tools import evidence_parser


def lg(x):
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)


def theta_mod(f, a, E):
    M = 1 << E
    q = 2 * pow(a, -1, M) % M
    return -sum((x * pow(q, k, M) for k, x in enumerate(f))) % M


def shadow(th, E, S):
    """Exact weighted L1 minimum, b != 0, by reduced-basis enumeration."""
    require(S > 0, 'S > 0')
    M = 1 << E
    metric = c.qm([[S * S, 0], [0, 1]])
    u, v = c.gauss([[1, th % M], [0, M]], metric)
    best = None
    for i in range(-3, 4):
        for j in range(-3, 4):
            b, A = (i * u[k] + j * v[k] for k in range(2))
            if not b:
                continue
            if b < 0:
                b, A = (-b, -A)
            item = (abs(A) + b * S, A, b)
            if best is None or item < best:
                best = item
    return best


def endpoint(f, J, N, a=3):
    E = N + J[0]
    M = 1 << E
    Fjs = []
    total = F(0)
    for j in range(N):
        total += f[j] * F(2, a) ** j
        Fjs.append(total)
    D = c.qm([[N, sum(Fjs)], [sum(Fjs), sum(t * t for t in Fjs)]])
    require(D.det() > 0, 'D.det() > 0')
    Q = D.inv()
    th = theta_mod(f[:N], a, E)
    S = sum(abs(f[j]) * F(2, a) ** j for j in range(N))
    T = S - abs(f[0])
    require(T > 0, 'T > 0')
    shape = F(1) + 2 * abs(f[0]) / T
    basis = c.gauss([[1, -th % M], [0, M]], Q)
    sq = c.quadratic(basis[1], basis[1], Q)
    h, A, b = shadow(th, E, S)
    sb2 = F(M * M, N) / (h * h)
    require(sq >= sb2, 'sq >= sb2')
    dualbasis = c.gauss([[M, 0], [th, 1]], D)
    dualnum2 = c.quadratic(dualbasis[0], dualbasis[0], D)
    require(
        1 <= sq * dualnum2 / (M * M) <= F(4, 3),
        '1 <= sq * dualnum2 / (M * M) <= F(4, 3)',
    )
    if S <= M:
        require(
            dualnum2 >= h * h / (5 * shape * shape),
            'dualnum2 >= h * h / (5 * shape * shape)',
        )
        require(
            sq <= F(20, 3) * shape * shape * M * M / (h * h),
            'sq <= F(20, 3) * shape * shape * M * M / (h * h)',
        )
        require(
            sq / sb2 <= F(20 * N, 3) * shape * shape,
            'sq / sb2 <= F(20 * N, 3) * shape * shape',
        )
    return dict(
        Q=Q,
        S=S,
        E=E,
        th=th,
        sq=sq,
        sb2=sb2,
        shape=shape,
        h=h,
        A=A,
        b=b,
        dualnum2=dualnum2,
        basis=basis,
    )


def small_audit():
    rng = random.Random(304)
    enum = images = cross = 0
    for e in range(1, 9):
        M = 1 << e
        for th in range(M):
            for S in (F(1, 3), F(1), F(7, 2), F(3 * M)):
                h, A, b = shadow(th, e, S)
                bound = int(h / S)
                direct = min(
                    min(bb * th % M, -bb * th % M) + bb * S
                    for bb in range(1, bound + 1)
                )
                require(h == direct, 'h == direct')
                if e > 1:
                    previous = shadow(th, e - 1, S)[0]
                    require(h <= 2 * previous, 'h <= 2 * previous')
                enum += 1
    for a, eta in ((3, 1), (5, 1), (3, -1)):
        for _trial in range(18):
            word = [rng.randrange(2) for _ in range(200)]
            f, J = c.word_source(word, 24)
            f = [eta * x for x in f]
            for n in range(2, 7):
                N = 2 * n
                if not any(f[1:N]):
                    continue
                r = endpoint(f, J, N, a)
                Q, hb, _, _, _ = rectangle(f, n, N - 1, a, True)
                require(r['Q'] == Q, "Q == r['Q']")
                require(
                    hb == (1, -r['th'] % (1 << r['E']), 1 << r['E']),
                    "hb == (1, -r['th'] % (1 << r['E']), 1 << r['E'])",
                )
                images += 1
    for _ in range(400):
        E = rng.randrange(1, 12)
        M = 1 << E
        th = rng.randrange(M)
        S = F(rng.randrange(1, 15), rng.randrange(1, 15))
        b, bp = (rng.randrange(1, 20), rng.randrange(1, 20))
        A = b * th + rng.randrange(-10, 11) * M
        Ap = bp * th + rng.randrange(-10, 11) * M
        if A * bp != Ap * b:
            require(
                (abs(A) + b * S) * (abs(Ap) + bp * S) >= S * M,
                '(abs(A) + b * S) * (abs(Ap) + bp * S) >= S * M',
            )
            cross += 1
    print(
        json.dumps(
            dict(
                test='audit',
                l1_minima=enum,
                endpoint_images=images,
                cross_products=cross,
                passed=True,
            )
        ),
        flush=True,
    )


def show(label, f, J, n, a=3, bank=None):
    N = 2 * n
    r = endpoint(f, J, N, a)
    base = a**n * 2 ** J[0]
    nu = r['sq']
    if bank is not None:
        require(
            (bank - r['th']) % (1 << r['E']) == 0,
            "(bank - r['th']) % (1 << r['E']) == 0",
        )
        selected = next(z for z in r['basis'] if bank * z[0] + z[1])
        nu = c.quadratic(selected, selected, r['Q'])
        T = r['S'] - abs(f[0])
        if (1 << r['E']) * T > N * (abs(bank) + r['S']) ** 2:
            require(r['h'] == abs(bank) + r['S'], 'unique integer shadow')
            require(
                bank * r['basis'][0][0] + r['basis'][0][1] == 0,
                'shortest direction is bank root',
            )
            require(nu == r['sq'], 'second minimum is nonroot minimum')
    print(
        json.dumps(
            dict(
                label=label,
                n=n,
                H=N - 1,
                E=r['E'],
                second_rate=(lg(r['sq']) / 2 - lg(base)) / n,
                nonroot_rate=(lg(nu) / 2 - lg(base)) / n,
                shadow_rate=(lg(r['sb2']) / 2 - lg(base)) / n,
                excess_bits=lg(r['sq'] / r['sb2']) / 2,
                excess_bound_bits=lg(F(20 * N, 3) * r['shape'] ** 2) / 2,
                shadow_height_bits=lg(r['h']),
                shadow_b=str(r['b']),
                shadow_A=str(r['A']),
                passes=r['sq'] ** 5 <= base**10 * 2 ** (4 * n),
                source_bits=lg(r['S']),
            )
        ),
        flush=True,
    )


def fixtures():
    w, _ = critical_entropic(6000, 3)
    f, J = c.word_source(w, 450)
    for n in (28, 60, 119, 150, 181):
        show('critical', f, J, n)
    for label, fn in (('paired', paired_word), ('alternating', alternating_word)):
        f, J = c.word_source(fn(100)[0], 250)
        for n in (18, 28, 60, 100):
            show(label, f, J, n)
    for seed, a, eta in ((27, 3, 1), (6171, 3, 1), (7, 5, 1), (17, 3, -1)):
        f, J, _ = c.orbit_source(seed, 105, a, eta)
        for n in (6, 13, 30, 50):
            show(f'actual{seed}_{a}_{eta}', f, J, n, a, (a - 2) * seed + eta)


def stability_checks():
    """Check the cofinal proof's finite cross-precision implications."""
    count = 0
    for label, numerator, denominator in [
        ('integer', 28, 1),
        ('rational', 1, 3),
        ('lacunary', 0, 1),
    ]:
        previous = None
        for N in range(2, 258, 2):
            M, S = 1 << N, F(N + 1)
            if label == 'lacunary':
                factorial, k, th = 1, 1, 0
                while factorial < N:
                    if k >= 2:
                        th += 1 << factorial
                    k += 1
                    factorial *= k
            else:
                th = numerator * pow(denominator, -1, M) % M
            h, A, b = shadow(th, N, S)
            require(h * h <= 9 * M * S, 'pigeonhole height bound')
            if label != 'lacunary' and (abs(numerator) + denominator * S) ** 2 < S * M:
                require(
                    (h, A, b)
                    == (abs(numerator) + denominator * S, numerator, denominator),
                    'eventual exact rational shadow',
                )
            if previous is not None:
                N0, S0, h0, A0, b0 = previous
                h_at_old = abs(A) + b * S0
                if h0 * h_at_old < S0 * (1 << N0):
                    require(A * b0 == A0 * b, 'small consecutive shadows stabilize')
            previous = (N, S, h, A, b)
            count += 1
    require(count == 384, 'complete cross-precision grid')


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        small_audit()
        fixtures()
        stability_checks()
    rows = [json.loads(line) for line in captured.getvalue().splitlines()]
    require(
        rows[0]
        == dict(
            test='audit',
            l1_minima=2040,
            endpoint_images=265,
            cross_products=398,
            passed=True,
        ),
        'complete audit grid',
    )
    require(len(rows[1:]) == 29, 'complete fixture grid')
    require(all(row['passes'] for row in rows[1:]), 'finite endpoint rate tests')
    f, clock, _ = c.orbit_source(7, 10)
    root_case = endpoint(f, clock, 8)
    require(
        (root_case['th'] - 8) % (1 << root_case['E']) == 0,
        'actual seed-seven bank congruence',
    )
    root = (1, -8)
    require(
        8 * root[0] + root[1] == 0 and c.quadratic(root, root, root_case['Q']) > 0,
        'admissible root has positive length and zero value',
    )
    nonroot = next(z for z in root_case['basis'] if 8 * z[0] + z[1])
    require(
        (8 * nonroot[0] + nonroot[1]) % (1 << root_case['E']) == 0,
        'selected seed-seven nonroot pays precision',
    )
    (output / 'comparisons.jsonl').write_text(captured.getvalue())
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
