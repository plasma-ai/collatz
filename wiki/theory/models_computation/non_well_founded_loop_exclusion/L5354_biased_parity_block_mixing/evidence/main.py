"""Exact finite checks for biased parity block mixing.

Run from the repository root with uv run --no-sync python and this path.
Checks all parity swaps through length 12, four overlap-energy identities,
translated cell estimates, and rational full laws at lengths 14 and 16.
Arithmetic is exact Python integer/Fraction arithmetic. Runtime is under
a minute. These finite checks do not establish the asymptotic theorem.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product
from typing import Any

from tools import Checker, evidence_parser


def residue(bits: tuple[int, ...]) -> int:
    """Compute the inverse parity residue by the exact modular formula."""
    mod = 1 << len(bits)
    inv3 = pow(3, -1, mod)
    r, w = (0, 1)
    for i, b in enumerate(bits):
        if b:
            w = w * inv3 % mod
            r = (r - (1 << i) * w) % mod
    return r


def q_numerator(counts: Counter[int], N: int, lam: int) -> Fraction:
    """Compute interval energy directly by moving the counting window."""
    den = sum(counts.values())
    c = [counts.get(i, 0) for i in range(N)]
    window = sum(c[:lam])
    sumsquare = 0
    for t in range(N):
        sumsquare += (N * window - lam * den) ** 2
        window += c[(t + lam) % N] - c[t]
    return Fraction(sumsquare, N * N * den * den)


def verify_mixing() -> list[dict[str, Any]]:
    """Check inverse coding, swaps, overlap energies and finite block laws."""
    records = []
    swaps = 0
    for M in range(2, 13):
        mod = 1 << M
        for bits in product((0, 1), repeat=M):
            r = residue(bits)
            orbit = r
            for expected_bit in bits:
                if orbit % 2 != expected_bit:
                    raise ValueError(
                        'Inverse parity coding disagrees with actual iteration'
                    )
                orbit = orbit // 2 if orbit % 2 == 0 else (3 * orbit + 1) // 2
            for j in range(M - 1):
                if bits[j : j + 2] != (0, 1):
                    continue
                alt = (*bits[:j], 1, 0, *bits[j + 2 :])
                diff = (1 << j) * pow(3, -sum(bits[:j]) - 1, mod) % mod
                if not (residue(alt) - r) % mod == diff:
                    raise ValueError(
                        'Failed exact check: (residue(alt) - r) % mod == diff'
                    )
                swaps += 1
    records.append({'swap_M_max': 12, 'exact_checks': swaps})
    checks = []
    for pair_count, b, g in [(1, 1, 1), (2, 1, 1), (2, 2, 1), (3, 1, 1)]:
        V = 2 * pair_count + b + g + 1
        N = 1 << V
        h, hp = (1 << V - b, 1 << V - b - g)
        lam = h + hp
        coeff = [(1 << 2 * j) * (2 * j + 1) % N for j in range(pair_count)]
        group, w = ([], 1)
        while not group or w != 1:
            group.append(w)
            w = 3 * w % N
        if not len(group) == 1 << V - 2:
            raise ValueError('Failed exact check: len(group) == 1 << V - 2')
        measured = Fraction(0)
        for w in group:
            counts = Counter(
                sum((e * a * w for e, a in zip(eps, coeff))) % N
                for eps in product((0, 1), repeat=pair_count)
            )
            q = q_numerator(counts, N, lam)
            measured += q / len(group)
            for shift in (0, w, (w * w + 7) % N):
                cells = [0] * (1 << b)
                for x, count in counts.items():
                    cells[(x + shift) % N // h] += count
                tv = sum(
                    max(Fraction(c, 1 << pair_count) - Fraction(1, 1 << b), 0)
                    for c in cells
                )
                excess = max(tv - Fraction(1, 1 << g), 0)
                if not excess**2 <= Fraction(1 << b, hp + 1) * q:
                    raise ValueError(
                        'Failed exact check: excess ** 2 <= Fraction(1 << b, hp + 1) * q'
                    )
        expected = Fraction(1, 1 << pair_count) * (lam - Fraction(lam * lam, N))
        if not measured == expected:
            raise ValueError((pair_count, b, g, measured, expected))
        checks.append(
            {
                'pair_count': pair_count,
                'b': b,
                'g': g,
                'V': V,
                'group_size': len(group),
                'Q': str(measured),
            }
        )
    records.append({'smoothing_exact': checks})
    for M, V, b, g, pair_count, p in [
        (14, 7, 1, 1, 2, Fraction(2, 3)),
        (16, 7, 1, 1, 2, Fraction(3, 4)),
    ]:
        N, mod = (1 << V, 1 << M)
        m, period = (M - V, 1 << V - 2)
        law = [Fraction(0)] * period
        law[0] = 1
        for _ in range(m):
            law = [(1 - p) * law[j] + p * law[(j - 1) % period] for j in range(period)]
        eps = sum(abs(a - Fraction(1, period)) for a in law) / 2
        masses = [Fraction(0)] * (1 << b)
        for bits in product((0, 1), repeat=M):
            s = sum(bits)
            masses[residue(bits) >> M - b] += p**s * (1 - p) ** (M - s)
        tv = sum(abs(a - Fraction(1, 1 << b)) for a in masses) / 2
        rhs2 = (1 << b) * ((1 << g) + 1) * ((1 - p * (1 - p)) ** pair_count + eps)
        if not max(tv - Fraction(1, 1 << g), 0) ** 2 <= rhs2:
            raise ValueError(
                'Failed exact check: max(tv - Fraction(1, 1 << g), 0) ** 2 <= rhs2'
            )
        records.append(
            {'full_law_M': M, 'omega': str(p), 'TV': str(tv), 'binomial_TV': float(eps)}
        )
    return records


def main() -> int:
    """Recompute the finite checks; explicit exceptions remain active under -O."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    results = []
    results.extend(verify_mixing())
    checker.check('inverse parity swap coverage', results[0]['exact_checks'] == 20481)
    checker.check('four overlap identities', len(results[1]['smoothing_exact']) == 4)
    checker.check('two rational full-law checks', len(results) == 4)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
