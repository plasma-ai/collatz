# evidence: entry
"""Enumerate the specified fixed-endpoint fold candidates exactly.

Command: uv run --no-sync python -O
wiki/research/g0_cycles/integral_return_folding/evidence/endpoint_folds.py

Default and quick both enumerate all targets of QOPPQ, QOPPQQ and QOPPQQQ
fixing a Q-fixed state, and every 17-bit target for the Q-to-P and P-to-Q
fixed-endpoint conditions across QOPPQ. Integer and Fraction arithmetic;
allow two minutes and 256 MiB. Dependencies are local helpers and tools.
The enumeration has no multiplier or carry bound. It proves no finite normal
closure for the nonidentity candidates, and no all-source exclusion.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations, product
from math import comb

from util.finite_folds import (
    CHECK as ROW_CHECK,
    affine,
    bits,
    compose,
    emit,
    numerator,
    state_map,
)

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
State = tuple[int, int]
Candidate = tuple[int, State, State]


def require(ok: object, label: str) -> None:
    """Keep every enumeration obligation active under optimized Python."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def normalize(slope: F) -> tuple[int, int] | None:
    """Keep exactly positive mu/3^d with mu odd and prime to three."""
    if slope <= 0 or slope.numerator % 2 == 0:
        return None
    mu, den, d = slope.numerator, slope.denominator, 0
    while den % 3 == 0:
        den //= 3
        d += 1
    if den != 1:
        return None
    while mu % 3 == 0:
        mu //= 3
        d -= 1
    return mu, d


def state_at(mu: int, d: int, center: F, value: F) -> State | None:
    """Recover the normalized carry from the specified fixed-point value."""
    c = F(3) ** d * value - mu * center
    m = c if d >= 0 else c * 3 ** (-d)
    return (d, m.numerator) if m.denominator == 1 else None


def q_numerators() -> tuple[int, ...]:
    """All ten target fixed values of the Q block."""
    return tuple(sorted(numerator(w) for w in product((0, 1), repeat=5) if sum(w) == 3))


def fixed_q_windows() -> None:
    """Complete target enumeration at a single Q-fixed endpoint."""
    for suffix, expected in enumerate((3, 38, 1283)):
        name = 'QOPPQ' + 'Q' * suffix
        source = bits(name)
        k, a = sum(source), len(source)
        delta = 2**a - 3**k
        denominator = 5 * numerator(source) - 23 * delta
        require(denominator > 0, 'positive slope denominator in the named windows')
        factor = denominator
        while factor % 3 == 0:
            factor //= 3
        powers = tuple(3 ** (k - 1 - i) for i in range(k))
        twos = tuple(2**i for i in range(a))
        candidates: set[tuple[int, State]] = set()
        choices = 0
        nqs = q_numerators()
        for indices in combinations(range(a), k):
            nt = sum(p * twos[i] for p, i in zip(powers, indices, strict=True))
            choices += 1
            for nq in nqs:
                top = 5 * nt - nq * delta
                # The reduced denominator may contain only powers of three.
                if top <= 0 or top % factor:
                    continue
                normalized = normalize(F(top, denominator))
                if normalized is None:
                    continue
                mu, d = normalized
                s = state_at(mu, d, F(23, 5), F(nq, 5))
                if s is None:
                    continue
                target = tuple(int(i in indices) for i in range(a))
                require(emit(mu, s, bits('Q'))[1] == s, 'specified Q fixed state')
                require(emit(mu, s, source) == (target, s), 'whole fixed-window row')
                require(
                    compose(state_map(mu, s), affine(source))
                    == compose(affine(target), state_map(mu, s)),
                    'fixed-window affine identity',
                )
                candidates.add((mu, s))
        require(choices == comb(a, k), 'every same-weight target included')
        require(len(candidates) == expected, 'complete fixed-Q candidate count')
        require((1, (0, 0)) in candidates, 'identity is retained')
        print(name, 'complete target choices', choices, 'candidates', len(candidates))


def paired_endpoints() -> None:
    """Enumerate all target weights for the two different fixed endpoints."""
    source = bits('QOPPQ')
    k, a, ns = sum(source), len(source), numerator(source)
    candidates: dict[str, set[Candidate]] = {'QP': set(), 'PQ': set()}
    endpoints = []
    for np in (5, 7, 10):
        for nq in q_numerators():
            for kind, xi, vi, xe, ve in (
                ('QP', F(23, 5), F(nq, 5), F(-5), F(-np)),
                ('PQ', F(-5), F(-np), F(23, 5), F(nq, 5)),
            ):
                denominator = 5 * (ns - 2**a * xe + 3**k * xi)
                require(
                    denominator != 0 and denominator.denominator == 1,
                    'nondegenerate integral endpoint equation',
                )
                divisor = abs(denominator.numerator)
                while divisor % 3 == 0:
                    divisor //= 3
                endpoints.append(
                    (
                        kind,
                        xi,
                        vi,
                        xe,
                        ve,
                        denominator.numerator,
                        divisor,
                        int(5 * vi),
                        int(5 * ve),
                    )
                )
    choices = 0
    threes = tuple(3**h for h in range(a + 1))
    for target in product((0, 1), repeat=a):
        h, nt = sum(target), numerator(target)
        choices += 1
        for kind, xi, vi, xe, ve, denominator, divisor, vi5, ve5 in endpoints:
            top = threes[h] * vi5 + 5 * nt - 2**a * ve5
            if top * denominator <= 0 or top % divisor:
                continue
            slope = F(3) ** (k - h) * F(top, denominator)
            normalized = normalize(slope)
            if normalized is None:
                continue
            mu, d = normalized
            s = state_at(mu, d, xi, vi)
            t = state_at(mu, d + k - h, xe, ve)
            if s is None or t is None:
                continue
            require(emit(mu, s, source) == (target, t), 'complete paired endpoint row')
            require(emit(mu, s, bits(kind[0]))[1] == s, 'initial fixed endpoint')
            require(emit(mu, t, bits(kind[1]))[1] == t, 'terminal fixed endpoint')
            require(
                compose(state_map(mu, t), affine(source))
                == compose(affine(target), state_map(mu, s)),
                'paired endpoint affine identity',
            )
            candidates[kind].add((mu, s, t))
    require(choices == 2**17, 'every 17-bit target included')
    identity = (1, (0, 0), (0, 0))
    require(candidates['QP'] == {identity}, 'Q-to-P has only the identity candidate')
    require(len(candidates['PQ']) == 24, 'P-to-Q has twenty-four candidates')
    require(identity in candidates['PQ'], 'P-to-Q identity retained')
    for kind, found in candidates.items():
        print(kind, 'complete candidates', len(found))


def main() -> int:
    """Replay the full candidate domains without a closure-search cutoff."""
    evidence_parser(__doc__).parse_args()
    fixed_q_windows()
    paired_endpoints()
    print('No finite-normal-closure verdict is claimed for nonidentity candidates.')
    return max(CHECK.finish(), ROW_CHECK.finish())


if __name__ == '__main__':
    raise SystemExit(main())
