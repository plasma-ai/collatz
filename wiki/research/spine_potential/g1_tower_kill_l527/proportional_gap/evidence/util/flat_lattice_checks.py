"""Exact coefficient bounds, complete flat lattice and triangular-tail tests.

Required inputs are local exact integer witnesses, never cached successes.
All checks remain active under optimized Python. No output files are written.
"""

from __future__ import annotations

import gzip
import json
from collections import deque
from math import gcd, isqrt
from pathlib import Path

from flint import arb, arb_mat, ctx, fmpq, fmpq_mat, fmpz_mat, nmod_mat

from tools import Checker

from . import scalar_deformation as S
from .asymmetric_windows import expected
from .integral_selection_checks import check_minors, coefficient_row_count
from .real_selection_checks import polynomials
from .scalar_common import bank, vp_int

ASSETS = Path(__file__).resolve().parents[1] / 'assets/flat_lattice'
PRIME = 1000000007


def need(ok: bool, message: str) -> None:
    """Require an exact or rigorously enclosed check, including under Python -O."""
    if not ok:
        raise ValueError(message)


def parameters(h: int, d: int) -> tuple[int, int, int, int]:
    """Return contact, normalization, scalar degree and last triangular index."""
    m, dd = 18 * h // 5, h // 6
    kap = (m + h + 1) * (m + h) // 2 - h * (h + 1) - (dd + 1) ** 2
    ee = max(expected(h, m, de)[5] for de in range(-dd, dd + 2))
    top = (1 + isqrt(1 + 8 * (kap - 1))) // 2
    return kap, ee, 2 * h * m - h * h + d, top


def row_scaling(checker: Checker) -> None:
    """Check every nonzero shifted entry against the uniform integer row bound."""
    for h, a, d, count_expected, max_expected in (
        (6, 3, 60, 1807308, 307),
        (6, 5, 60, 1807308, 448),
        (12, 3, 120, 34509805, 612),
    ):
        cs, outs = S.columns(h, a)
        degree = max(p.degree() for c in cs for p in c)
        scales = [
            fmpq(a ** (22 * h + k), 2 ** (13 * k // 10)) * 2 ** ((13 * d + 9) // 10)
            for k in range(degree + d + 1)
        ]
        bound = 2 ** (32 * h + (13 * d + 9) // 10 + 10) * a ** (22 * h + d)
        count, bits = 0, 0
        for c, o in zip(cs, outs):
            for p in [*c, o[0]]:
                for j, v in enumerate(p):
                    if not v:
                        continue
                    for shift in range(d + 1):
                        z = v * scales[j + shift]
                        need(
                            z.q == 1 and abs(z) <= bound,
                            'integer coefficient-row bound',
                        )
                        bits = max(bits, abs(int(z)).bit_length())
                        count += 1
        need(
            (count, bits) == (count_expected, max_expected),
            'complete row-scaling domain',
        )
        checker.check(f'h={h},a={a},d={d}: all descent and scalar row shifts', True)


def source_degree(h: int) -> int:
    """Compute the numerator-degree upper bound from all geometric node subsets."""
    m, dd = 18 * h // 5, h // 6
    top = 0
    for de in range(-dd, dd + 2):
        ms = [m - de, m + de]
        nodes = sorted([k for v in ms for k in range(v + 1, m + h + 1)], reverse=True)
        need(len(nodes) == 2 * h, 'complete geometric node strings')
        sums = [0]
        for k in nodes:
            sums.append(sums[-1] + k)
        for i, ss in enumerate(sums):
            degree = ss - i * (i + 1) // 2
            top = max(top, degree)
            for v in ms:
                j = v - i
                if j >= 0:
                    top = max(top, degree + j * (j - 1) // 2)
    return top


def tails(checker: Checker) -> None:
    """Check sparse-tail divisors, terminal support elimination and both controls."""
    for h, required in zip((6, 12, 18, 30, 60, 120), (42, 190, 600, 1619, 6390, 25892)):
        kap, ee, degree, top = parameters(h, 10 * h)
        tris = [j * (j - 1) // 2 for j in range(top + 1)]
        shadows = {}
        for n in range(2, top + 1):
            for j in range(n):
                shift = tris[n] - tris[j]
                if h * h <= shift <= degree:
                    need(
                        (n - j) * (n + j - 1) == 2 * shift,
                        'triangular difference factorization',
                    )
                    shadows.setdefault(shift, set()).add(n)
        best = None
        for shift in range(h * h, degree + 1):
            n = top
            while n in shadows.get(shift, set()):
                n -= 1
            exponent = max(0, tris[n] + 11 * n + 10 - ee)
            best = exponent if best is None else min(best, exponent)
        need(
            best == required, 'best one-tail necessary divisor over every allowed shift'
        )

        width = 3 * h
        gap = degree - width + 1
        qsrc = source_degree(h)
        qq = qsrc + 10 * h
        equations = {}
        for k in set(tris):
            if qq < k < kap:
                equations.setdefault(k, set()).add(0)
        for v in set(tris):
            for i in range(width):
                k = gap + i + v
                if qq < k < kap:
                    equations.setdefault(k, set()).add(i + 1)
        uses = [set() for _ in range(width + 1)]
        for k, row in equations.items():
            for j in row:
                uses[j].add(k)
        queue = deque(k for k, row in equations.items() if len(row) == 1)
        zero = set()
        while queue:
            k = queue.popleft()
            if len(equations[k]) != 1:
                continue
            j = next(iter(equations[k]))
            if j in zero:
                continue
            zero.add(j)
            for v in uses[j]:
                equations[v].discard(j)
                if len(equations[v]) == 1:
                    queue.append(v)
        need(
            len(zero) == (0 if h == 6 else width + 1),
            'complete terminal-contact elimination',
        )
        checker.check(
            f'h={h}: exact sparse divisor and terminal support equations', True
        )
        if h in (6, 12, 18):
            for a in (3, 5):
                rho = S.rho_coeffs(a, kap - 1)
                need(rho[0] != 0, 'nonzero constant theta coefficient')
                for n in range(2, top + 1):
                    k = tris[n]
                    v = rho[k]
                    need(
                        vp_int(int(v.p), a) - vp_int(int(v.q), a) == -(k + 11 * n + 10),
                        'exact prime-a theta denominator',
                    )
                if h in (6, 12):
                    _, outs = S.columns(h, a)
                    need(
                        max(o[1].degree() for o in outs) == qsrc,
                        'actual numerator degree and bound',
                    )
    checker.check('both multiplier controls and exact source degree bounds', True)


def finite_lattice(checker: Checker) -> None:
    """Certify the full integer flat kernel, its prices and scalar-image boundary."""
    with gzip.open(ASSETS / 'full_flat_h6_d15_g36.json.gz', 'rt') as stream:
        data = json.load(stream)
    need(
        (data['h'], data['a'], data['d'], data['gap']) == (6, 3, 15, 36),
        'full flat domain',
    )
    rows = [[int(x, 16) for x in row] for row in data['rows']]
    base = fmpz_mat(rows)
    need((base.nrows(), base.ncols()) == (103, 1280), 'full flat matrix dimensions')
    cs, outs = S.columns(6, 3)
    fs, gs = [], []
    for row in rows:
        _, (ff, gg) = polynomials(row, 15, cs, outs)
        need(
            ff[0].q == 1 and all(not ff[k] for k in range(1, 36)),
            'exact flat identities',
        )
        fs.append(ff)
        gs.append(gg)
    records = json.loads((ASSETS / 'primitive_minors.json').read_text())['records']
    check_minors(base, records)
    aa, _ = S.blocks(cs, 15, PRIME)
    need(
        aa.rank() == coefficient_row_count(cs, 15) == 1145,
        'complete rational source rank',
    )
    jets = [
        [
            S.modq(o[0][k - s], PRIME) if 0 <= k - s < len(o[0]) else 0
            for o in outs
            for s in range(16)
        ]
        for k in range(1, 36)
    ]
    combined = nmod_mat(
        aa.nrows() + 35, 1280, aa.entries() + [v for row in jets for v in row], PRIME
    )
    need(combined.rank() == 1177, 'complete rational flat-kernel dimension')
    phi = [int(f[0]) for f in fs]
    need(all(phi) and gcd(*phi) == 10 * 3**18, 'full constant-image ideal')
    checker.check(
        'complete primitive rank-103 flat kernel, all primes and all constants', True
    )

    gram = base * base.transpose()
    need(
        all(0 < gram[i, i] < 2**368 for i in range(103)),
        'last-minimum upper certificate',
    )
    old_precision = ctx.prec
    try:
        ctx.prec = 4096
        inverse = arb_mat(gram).inv()
        need(
            all(0 < inverse[i, i] < arb(2) ** (-338) for i in range(103)),
            'certified norms of every dual basis vector',
        )
    finally:
        ctx.prec = old_precision
    norms = [sum(map(abs, row)) for row in rows]
    best = min(range(103), key=lambda i: norms[i])
    need(
        norms[best].bit_length() == 182 and abs(phi[best]).bit_length() == 173,
        'complete nonzero-constant one-norm witness',
    )
    ff, gg = fs[best], gs[best]
    need(
        sum(abs(ff[k]) for k in range(36, len(ff))) < abs(ff[0]),
        'constant-tail dominance',
    )
    pair = [x(1) * 2 * 3**508 for x in (ff, gg)]
    need(all(x.q == 1 for x in pair), 'entire original normalizer')
    f, g = [int(x) for x in pair]
    content = gcd(f, g)
    f, g = f // content, g // content
    need(
        f * g < 0 and (abs(f) + abs(g)).bit_length() == 974,
        'primitive complete ordinary pair height',
    )
    need(vp_int(f * bank(3, 1, 10, 4096) - g, 2) == 813, 'primitive bank valuation')
    checker.check(
        'all-vector lower bound 2^169, nonzero-constant upper bound 2^182, margin minus161',
        True,
    )

    # Six exact rational null vectors certify the scalar-image upper rank.
    coeffs = [[f[k] for f in fs] for k in range(232)]
    integer = fmpz_mat([S.primitive_coeff_row(row) for row in coeffs])
    modular = nmod_mat(232, 103, [int(x) % PRIME for x in integer.entries()], PRIME)
    rr, rank = modular.rref()
    need(rank == 97, 'scalar-image modular lower rank')
    piv = [next(j for j in range(103) if rr[i, j]) for i in range(rank)]
    free = [j for j in range(103) if j not in piv]
    rt, rrank = modular.transpose().rref()
    need(rrank == rank, 'transpose rank')
    rid = [next(j for j in range(232) if rt[i, j]) for i in range(rank)]
    pp = fmpq_mat([[integer[i, j] for j in piv] for i in rid])
    rhs = fmpq_mat([[integer[i, j] for j in free] for i in rid])
    xx = pp.solve(rhs, algorithm='dixon')
    null = fmpq_mat(103, 6)
    for c, j in enumerate(free):
        null[j, c] = 1
        for i, k in enumerate(piv):
            null[k, c] = -xx[i, c]
    need(
        not any((fmpq_mat(integer) * null).entries()),
        'all exact scalar-null coefficients',
    )
    jet132 = nmod_mat(
        [[S.modq(x, PRIME) for x in coeffs[k]] for k in range(36, 132)], PRIME
    )
    need(jet132.rank() == 96, 'gap132 full row rank')
    with_constant = nmod_mat(
        97, 103, jet132.entries() + [v % PRIME for v in phi], PRIME
    )
    need(with_constant.rank() == 97, 'gap132 nonzero constant')
    jet133 = nmod_mat(
        [[S.modq(x, PRIME) for x in coeffs[k]] for k in range(36, 133)], PRIME
    )
    need(jet133.rank() == 97, 'gap133 exhausts exact scalar image')
    checker.check(
        'exact degree15 scalar image rank129, gap132 feasible, gap133 impossible', True
    )


def run(checker: Checker, quick: bool = False) -> None:
    """Run all retained flat-lattice checks without reducing the quick domain."""
    if quick:
        print('FULL COVERAGE: the flat-lattice suite has no reduced quick domain.')
    row_scaling(checker)
    tails(checker)
    finite_lattice(checker)
