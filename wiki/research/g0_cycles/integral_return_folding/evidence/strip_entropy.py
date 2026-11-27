# evidence: entry
"""Check the finite combinatorial strip formula by an independent two-state DP.

Run from the repository root with uv run --no-sync python -O and this path.
Default and --quick check all 400 rational rotation cases, including arc
endpoints. Exact fractions and integers only. The asymptotic irrational
rotation argument and the scalar-information barrier are proved in prose;
these finite examples do not supply either infinite conclusion.
Dependencies are the Python standard library and the repository tools
package. The full replay normally takes under one second and uses far
less than 1 GiB.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser


def main() -> int:
    """Compare every exact finite count with the disjoint-edge product."""
    evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    count = 0
    for theta in (F(19, 12), F(27, 17), F(65, 41), F(485, 306)):
        alpha = theta - 1
        for width in (F(11, 10), F(3, 2), F(17, 10), F(19, 10), F(199, 100)):
            d = width - 1
            for phase in (F(0), F(1, 7), F(2, 3), d):
                for length in (1, 2, 5, 12, 31):
                    phis = [(phase + j * theta) % 1 for j in range(length + 1)]
                    floors = [int(phase + j * theta) for j in range(length + 1)]
                    eligible = sum(x < d for x in phis)
                    edges = [j for j in range(length) if phis[j] < max(d - alpha, 0)]
                    if not check.check(
                        'forbidden edges are disjoint',
                        all(j + 1 not in edges for j in edges),
                    ):
                        return check.finish()
                    previous = {b: 1 for b in (0, 1) if b == 0 or phis[0] < d}
                    for j in range(length):
                        current = {}
                        for b in (0, 1):
                            if b and not phis[j + 1] < d:
                                continue
                            current[b] = sum(
                                n
                                for a, n in previous.items()
                                if floors[j + 1] - floors[j] + a - b >= 1
                            )
                        previous = current
                    formula = 2 ** (eligible - 2 * len(edges)) * 3 ** len(edges)
                    if not check.check(
                        'exact fixed-phase count', sum(previous.values()) == formula
                    ):
                        return check.finish()
                    count += 1
    check.check('complete rational test domain', count == 400)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
