"""Check complete finite D23 affine machines for L4527."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from pathlib import Path

from language_checks import endpoint_checks, language_checks

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Keep all mathematical checks active under optimization."""
    if not condition:
        raise ValueError(message)


def maximum_odd_run(edges: dict[tuple[int, ...], list[tuple[int, ...]]]) -> int:
    """Compute the longest directed path, rejecting every all-one cycle."""
    visiting, memo = set(), {}

    def longest(state: tuple[int, ...]) -> int:
        if state in memo:
            return memo[state]
        require(state not in visiting, 'all-one output cycle')
        visiting.add(state)
        result = max((1 + longest(nxt) for nxt in edges[state]), default=0)
        visiting.remove(state)
        memo[state] = result
        return result

    return max(map(longest, edges))


def machine_checks() -> None:
    """Recompute every transition and the longest all-one output path."""
    data = json.loads(Path(__file__).with_name('machines.json').read_text())
    denominator = data['D']
    require(denominator == 2187, 'intercept denominator')
    delta = {0: {1: 1}, 1: {1: 2}, 2: {0: 0, 1: 3}, 3: {0: 0}}
    require(
        data['delta']
        == {str(q): {str(e): v for e, v in row.items()} for q, row in delta.items()},
        'language table',
    )
    sizes, bounds = {13: 55, 17: 12, 29: 24, 91: 12}, {13: 4, 17: 5, 29: 5, 91: 6}
    for unit, size in sizes.items():
        states = {tuple(row) for row in data['kernels'][str(unit)]}
        require(len(states) == size, 'complete table size')
        odd_edges: dict[tuple[int, ...], list[tuple[int, ...]]] = {}
        for c, b, q in states:
            state = c, b, q
            odd_edges[state] = []
            for e, next_q in delta[q].items():
                f = (e + b) % 2
                next_c = c + f - e
                next_b = (
                    3**f * b + f * denominator - unit * denominator * Q(3) ** next_c * e
                ) / 2
                require(next_b.denominator == 1, 'exact intercept numerator')
                nxt = next_c, next_b.numerator, next_q
                require(nxt in states, 'closed language edge')
                if f:
                    odd_edges[state].append(nxt)
        require(maximum_odd_run(odd_edges) == bounds[unit], 'odd-run bound')
        if unit in (29, 91):
            initial = (-4, -189, 3) if unit == 29 else (-5, 171, 3)
            require(initial in states, 'initial guarded state')
            wanted = Q(29, 27) if unit == 29 else Q(91, 81)
            require(
                min(unit * Q(3) ** c for c, _b, q in states if q == 0) == wanted,
                'return-start minimum slope',
            )


def guard_controls() -> None:
    """Verify the two original affine guards and explicit control failures."""
    for lift in range(6):
        x = 17 + 81 * lift
        require(Q(29 * x - 7, 81).denominator == 1, 'first original guard')
        x = 152 + 243 * lift
        require(Q(91 * x + 19, 243).denominator == 1, 'second original guard')
    require(Q(29 * 98 - 7, 81) == 35, 'control source')
    require((3 * 35 + 1) // 2 == 53, 'positive ternary output')
    require((3 * 35 - 1) // 2 == 52, 'signed failure')
    require((5 * 35 + 1) // 2 == 88, 'quinary failure')


def main() -> int:
    """Run every declared leg and propagate failures."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    for name, check in (
        ('all complete machine edges and output-run bounds', machine_checks),
        ('original guards and signed/quinary failures', guard_controls),
        ('complete recurrent products and partial resets', language_checks),
        ('complete smaller-source closure for sixty finite targets', endpoint_checks),
    ):
        try:
            check()
        except (ArithmeticError, ValueError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
