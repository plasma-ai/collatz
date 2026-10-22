"""Exact finite input and infinite-tail constants for L904.

From the repository root run uv run --no-sync python followed by this path.
Default and --quick agree. Follow all 50000 positive odd starts <=100000
to one, with failure on a loop or the step cap. Classify their first hits
of 3077 by last predecessor, retaining exact lengths and exponent sums.
Check the path from 27 and the rational inequalities bounding all larger
ancestors. Standard-library integer/Fraction arithmetic and tools only;
no output files, external data, cached success or floating point.
Expected runtime: a few seconds. The infinite and all-parameter conclusions
use the proof, including its uniqueness and analytic tail argument.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def odd_step(n: int) -> tuple[int, int]:
    """Return the literal positive odd step and its full exponent."""
    if n < 1 or n % 2 != 1:
        raise ValueError('The input is not a positive odd integer')
    value = 3*n + 1
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def first_arrival(start: int, root: int, cap: int) -> tuple[int, int, int] | None:
    """Classify the first hit, and still check the whole path to one."""
    n, length, total = start, 0, 0
    arrival = (0, 0, 0) if start == root else None
    seen = set()
    while n != 1:
        if length >= cap or n in seen:
            raise ValueError('The finite source did not reach one within the cap')
        seen.add(n)
        parent, exponent = odd_step(n)
        length += 1
        total += exponent
        if parent == root:
            if arrival is not None:
                raise ValueError('A source returned to the nonperiodic root')
            arrival = length, total, n
        n = parent
    return arrival


def main() -> int:
    """Classify the finite inputs and check the analytic tail constants."""
    evidence_parser(__doc__).parse_args()
    data = json.loads((Path(__file__).parent / 'assets' / 'transient.json').read_text())
    checks = Checker()
    root, child = data['root'], data['dominant_predecessor']
    limit, cap = data['source_limit'], data['step_cap']
    if (root, child, limit, data['odd_sources']) != (3077, 2051, 100000, 50000) or cap < 1:
        raise ValueError('The input does not cover the stated finite domain')
    observed = []
    sources = 0
    for start in range(1, limit + 1, 2):
        arrival = first_arrival(start, root, cap)
        if arrival is not None and arrival[0] > 0 and arrival[2] != child:
            observed.append([start, *arrival])
        sources += 1
    checks.check('complete finite first-arrival classification, including all 50000 sources',
                 sources == data['odd_sources'] and observed == data['off_branch_arrivals'])
    checks.check('actual dominant branch and nonperiodic positive root',
                 odd_step(child) == (root, 1)
                 and first_arrival(root, root, cap) == (0, 0, 0))
    growth = data['growth_path']
    checks.check('actual path from 27, with its last predecessor and full exponent sum',
                 growth == {'start': 27, 'odd_steps': 32, 'exponent_sum': 44,
                            'last_predecessor': 2051}
                 and first_arrival(growth['start'], root, cap)
                 == (growth['odd_steps'], growth['exponent_sum'], growth['last_predecessor'])
                 and 3**32 > 100 * 2**44)
    small_mass = sum((Fraction(3**steps, 2**total)**3
                      for _, steps, total, _ in observed), Fraction())
    tail = Fraction(root**3, 4*(limit-1)**2)
    checks.check('all other finite ancestors are larger than the root; cubic mass is below one tenth',
                 all(start > root for start, _, _, _ in observed)
                 and small_mass < Fraction(1, 10))
    checks.check('analytic infinite-source tail constant and uniform mass budget',
                 limit > root and limit % 2 == 0 and tail < 1
                 and 1 + small_mass + tail < 3)
    checks.check('strict rational comparison with the cycle-density contraction threshold',
                 Fraction(999997, 1000000) > Fraction(200000, 200001)
                 and Fraction(200000, 200001) == 1 / (1 + Fraction(3, 600000)))
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
