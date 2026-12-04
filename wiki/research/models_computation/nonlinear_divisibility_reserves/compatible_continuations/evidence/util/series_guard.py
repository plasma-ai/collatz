"""A symbolic parity-word test of the proposed real convergence criterion."""

from fractions import Fraction
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(parents=True, exist_ok=True)


def run():
    N = 1024
    O, powers = [], []
    o, p = 0, 1
    for i in range(N + 1):
        target = (1 << i) * (i + 1)
        while 3 * p <= target:
            o += 1
            p *= 3
        require(p <= target < 3 * p, 'exact floor logarithm')
        O.append(o)
        powers.append(p)

    e = [O[i + 1] - O[i] for i in range(N)]
    require(all(bit in (0, 1) for bit in e), 'binary parity word')
    require(all(e[i] + e[i + 1] >= 1 for i in range(N - 1)), 'no two zero steps')
    S = Fraction(0)
    for i in range(N):
        require(
            3 * powers[i] > (i + 1) * (1 << i), 'drift tends to infinity lower bound'
        )
        if e[i]:
            term = Fraction(1 << i, powers[i + 1])
            require(
                Fraction(1, 3 * (i + 1)) <= term < Fraction(1, i + 1),
                'harmonic-sized nonzero term',
            )
            S += term
    lower = sum((Fraction(1, 6 * j) for j in range(1, N // 2 + 1)), Fraction(0))
    require(S >= lower, 'dyadic-pair harmonic lower bound')
    out = {
        'checked_prefix': N,
        'odd_count': sum(e),
        'first_64_bits': e[:64],
        'O_N': O[-1],
        'partial_sum_floor': S.numerator // S.denominator,
        'harmonic_lower_floor': lower.numerator // lower.denominator,
        'claim': 'unbounded exponent drift alone does not imply real series convergence',
        'scope': 'symbolic parity word; no infinite ordinary source asserted',
    }
    (OUT / 'series_guard.json').write_text(json.dumps(out, indent=2) + '\n')
    return out
