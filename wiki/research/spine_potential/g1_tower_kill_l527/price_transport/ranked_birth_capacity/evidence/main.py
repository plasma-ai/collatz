"""Check three ranked resources and the exact formal positional-H1 ramp.

No inputs or optimizer are required. Integer/Fraction arithmetic checks all
fifteen weighted cases, the geometric peak and all positions in one hundred
runs. The default full replay ordinarily takes under a second. The infinite
diffuse limit is the written proof; this is not an integer orbit construction.
Run from the repository root with uv run --no-sync python and this file path.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
CHECKS = 0


def check(ok: bool, label: str) -> None:
    """Record an explicit check and stop at the first failure."""
    global CHECKS
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)
    CHECKS += 1


def reward(j: int, kind: str) -> F:
    """Evaluate the selected ranked mass of the first j births."""
    if kind == 'geometric':
        return F(2 * j + 28) - F(28, 2**j)
    if kind == 'harmonic':
        return sum((F(16 + j - r, r) for r in range(1, j + 1)), F(0))
    if kind == 'logarithmic':
        return sum((F(16 + j - r, r.bit_length()) for r in range(1, j + 1)), F(0))
    raise ValueError(kind)


def Ftotal(j: int) -> int:
    """Return the total mass of the first j births."""
    return j * (j + 31) // 2


def encode(q: int | F) -> list[str]:
    """Encode an exact rational without a decimal approximation."""
    q = F(q)
    return [hex(q.numerator), hex(q.denominator)]


def main() -> int:
    """Check every declared resource and all positions of the finite ramp."""
    evidence_parser('Check lossless ranked birth capacity.', quick=False).parse_args()
    rows = []
    for j in (4, 16, 64, 256, 1024):
        for kind in ('geometric', 'harmonic', 'logarithmic'):
            energy = reward(j, kind)
            total = Ftotal(j)
            check(0 <= energy <= total, 'weighted birth mass lies below total')
            rows.append(
                {
                    'j': j,
                    'kind': kind,
                    'energy': encode(energy),
                    'total': total,
                    'fraction': encode(energy / total),
                    'priced': encode(energy - F(total, 100)),
                }
            )

    for j in range(1, 301):
        direct = sum((F(16 + j - r, 2 ** (r - 1)) for r in range(1, j + 1)), F(0))
        check(direct == reward(j, 'geometric'), 'exact geometric closed form')
        change = reward(j + 1, 'geometric') - reward(j, 'geometric') - F(16 + j, 100)
        check(change == F(184 - j, 100) + F(14, 2**j), 'one-step price difference')
        check((change > 0) == (j <= 184), 'geometric peak index')

    maximum = reward(185, 'geometric') - F(Ftotal(185), 100)
    check(maximum == F(991, 5) - F(7, 2**183), 'exact maximum')
    # Beyond j=185 the rational linear term is at most -1/100,
    # whereas 14/2**185 < 1/100 and subsequently decreases.
    check(F(14, 2**185) < F(1, 100), 'infinite tail sign bound')

    # Formal one-even tape.  The subsequent anchor scores strictly decrease;
    # a point k into a run d is pd exactly when 5*k <= 2*d-1.
    start = 0
    for i in range(100):
        d = 16 + i
        anchor_score = 3 * d - 2 * start
        next_score = 3 * (d + 1) - 2 * (start + d + 1)
        check(next_score - anchor_score == 1 - 2 * d, 'decreasing future anchor score')
        for k in range(d):
            local_score = 3 * (d - k) - 2 * (start + k)
            check(
                (local_score >= next_score) == (5 * k <= 2 * d - 1),
                'complete formal pd interval',
            )
            if local_score >= next_score:
                check(5 * (d - k) >= 3 * d + 1, 'formal pd depths tend to infinity')
        start += d + 1

    out = Path(__file__).resolve().parent / 'output' / 'results.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        json.dumps(
            {
                'checks': CHECKS,
                'rows': rows,
                'exact_geometric_maximum': encode(maximum),
                'maximizing_birth_count': 185,
            },
            indent=2,
        )
        + '\n'
    )
    print(
        json.dumps(
            {
                'checks': CHECKS,
                'weighted_cases': len(rows),
                'maximizing_birth_count': 185,
                'output': str(out),
            }
        )
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
