"""Exact author checks of the derived finite current-letter classification.

Run from the repository root with uv run --no-sync python <this path>.
Fraction arithmetic; normally below one second. The proof derives the two
binary-sum cases and their q ranges. This is not a search over longer contexts.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(name: str, condition: bool) -> None:
    """Record an exact condition and stop on failure."""
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def native(digits: dict[tuple[int, int], int]) -> bool:
    """Check every possible native target exponent."""
    return all(
        a - digits[a, b] + digits[b, c] >= 1 for a, b, c in product((1, 5), repeat=3)
    )


def smooth(value: F) -> bool:
    """Check that the rational denominator contains only two and three."""
    denominator = value.denominator
    for prime in (2, 3):
        while denominator % prime == 0:
            denominator //= prime
    return denominator == 1


def main() -> int:
    """Check the complete classification derived in the proof."""
    evidence_parser(__doc__).parse_args()
    rows = set()
    for shifted, domain in ((False, range(5)), (True, range(4, 9))):
        for q in domain:
            B = F(2) ** q
            C, D = (B / 16, F(16)) if shifted else (F(1), B)
            K = (87 + 2 * B - 29 * C) / 60
            rho = {1: K - 1, 5: (B - K) / 29}
            d = {
                (1, 1): 0,
                (1, 5): q - 4 if shifted else 0,
                (5, 1): 4 if shifted else q,
                (5, 5): q,
            }
            require('binary power-load relation', 16 + B == 16 * C + D)
            require(
                'all offset equations',
                all(
                    K + 2**a * rho[b] - 3 * rho[a] == F(2) ** d[a, b]
                    for a, b in product((1, 5), repeat=2)
                ),
            )
            require('positive native target word', native(d))
            require(
                'smoothness classification',
                smooth(K) and all(smooth(r) for r in rho.values())
                if q % 4 == 0
                else not smooth(K),
            )
            if shifted:
                Kp, rp = (464 + B) / 480, (B - 16) / 480
                for a in (1, 5):
                    require(
                        'scalar-shift affine identity',
                        (K, rho[a]) == (F(3, 2) * Kp, Kp / 2 + 2 ** (a - 1) * rp),
                    )
            if q % 4 == 0:
                shift = 0 if K == 1 else 1 if F(3, 2) == K else 2
                for a, b in product((1, 5), repeat=2):
                    slope, offset = F(1), F(0)
                    for exponent in (a, b)[:shift]:
                        slope, offset = (
                            3 * slope / 2**exponent,
                            (3 * offset + 1) / 2**exponent,
                        )
                    require(
                        'endpoint cases are literal orbit shifts',
                        (K / 2 ** d[a, b], rho[a] / 2 ** d[a, b]) == (slope, offset),
                    )
            rows.add((q, str(K), str(rho[1]), str(rho[5]), smooth(K)))
    require('nine distinct normalized rows', len(rows) == 9)
    require(
        'exact three smooth cases',
        {(q, k) for q, k, lo, hi, sm in rows if sm}
        == {(0, '1'), (4, '3/2'), (8, '9/4')},
    )
    for shifted, q in ((False, -1), (False, 5), (True, 3), (True, 9)):
        d = {
            (1, 1): 0,
            (1, 5): q - 4 if shifted else 0,
            (5, 1): 4 if shifted else q,
            (5, 5): q,
        }
        require('adjacent outside range violates native positivity', not native(d))
    for row in sorted(rows):
        print(row)
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
