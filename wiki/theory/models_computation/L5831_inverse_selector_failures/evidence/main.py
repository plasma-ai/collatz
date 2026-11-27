"""Compute complete smaller unions for permanent saturation loss and eight packet exits.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5831_inverse_selector_failures/evidence/main.py

All inputs are embedded and arithmetic is exact. Runtime is seconds.
Failed guards raise even under python -O. The written proof states the
bridge from finite checks to any claimed infinite conclusion.
"""

from pathlib import Path
import runpy

from tools import Checker, evidence_parser

_core = runpy.run_path(
    str(
        Path(__file__).resolve().parents[2]
        / 'L5824_negative_reserve_minima/evidence/util/core.py'
    )
)
require = _core['require']
step = _core['step']
branch = _core['branch']
forward = _core['forward']
inverse = _core['inverse']
endpoint = _core['endpoint']
shadow_inverse = _core['shadow_inverse']
smaller = _core['smaller']
minimum = _core['minimum']
terminal_charge = _core['terminal_charge']
smaller_union = _core['smaller_union']
native_minimum = _core['native_minimum']


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    owners = smaller_union(718)
    check.check('global inverse minima', owners[637] == 637 and owners[717] == 223)
    check.check(
        'explicit inverse branches',
        endpoint(717, 'UV') == 637 and endpoint(717, 'PVVUVVVVV') == 223,
    )
    owners = {0: 0}
    built = 0
    specs = sorted((q * 8**r - 3, q, r) for q in (12, 60) for r in range(1, 5))
    expected = {
        (12, 1): 39,
        (12, 2): 363,
        (12, 3): 3279,
        (12, 4): 29523,
        (60, 1): 201,
        (60, 2): 1821,
        (60, 3): 16401,
        (60, 4): 147621,
    }
    for n, q, r in specs:
        for m in range(built + 1, n):
            x = m
            pending = []
            seen = set()
            while x not in owners:
                require(
                    x not in seen and len(pending) < 100000, 'Uncertified smaller orbit'
                )
                seen.add(x)
                pending.append(x)
                x = step(x)
            for y in pending:
                owners[y] = m
        built = n - 1
        check.check(f'exit has no smaller owner {q},{r}', q * 9**r - 3 not in owners)
        x = n
        steps = 0
        while x not in owners:
            require(steps < 100000, 'Unresolved forward meeting')
            x = step(x)
            steps += 1
        check.check(
            f'first complete merge {q},{r}', steps == 2 * r + 2 and x == expected[q, r]
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
