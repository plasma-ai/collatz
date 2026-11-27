"""Check L8421's finite certificate with exact integer arithmetic.

Domain: all 120 positive n < 131 coprime to 13; native offset is 13.
Every orbit must repeat within 42 transitions. Exhaustion fails.
Also checks the displayed primitive cycle. Normally a few seconds.
From the repository root:
uv run --no-sync python wiki/theory/models_computation/L8421_denominator_thirteen_minimum_barrier/evidence/main.py
--quick runs the same full range. No cached outputs or external inputs.
The written proof, not this check alone, supplies the unlimited-period claim.
"""

from collections import Counter
from math import gcd

from tools import Checker, evidence_parser


def step(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 13) // 2


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    witness = (
        131, 203, 311, 473, 716, 358, 179, 275, 419, 635, 959, 1445,
        2174, 1087, 1637, 2462, 1231, 1853, 2786, 1393, 2096, 1048, 524, 262,
    )
    checker.check('native witness edges', all(
        step(n) == witness[(i + 1) % len(witness)]
        for i, n in enumerate(witness)
    ))
    checker.check('witness primitive type and reduced denominator',
                  len(set(witness)) == len(witness) == 24
                  and sum(n % 2 for n in witness) == 15
                  and min(witness) == 131
                  and all(gcd(n, 13) == 1 for n in witness))
    starts = [n for n in range(1, 131) if gcd(n, 13) == 1]
    checker.check('complete smaller-minimum domain', len(starts) == 120)
    counts: Counter[tuple[int, int, int]] = Counter()
    longest = transient = 0
    for start in starts:
        seen: dict[int, int] = {}
        rows: list[int] = []
        x = start
        for _ in range(43):
            if x in seen:
                break
            seen[x] = len(rows)
            rows.append(x)
            x = step(x)
        if not checker.check(f'repetition for {start}', x in seen and len(rows) <= 42):
            continue
        cycle = rows[seen[x]:]
        key = min(cycle), len(cycle), sum(n % 2 for n in cycle)
        counts[key] += 1
        longest = max(longest, len(rows))
        transient = max(transient, seen[x])
        checker.check(f'no smaller positive-excess cycle from {start}',
                      key[0] >= 131 or 2 * key[2] <= key[1])
    checker.check('exact reached types and coverage', counts == {
        (1, 4, 1): 92, (131, 24, 15): 26, (211, 8, 5): 1, (259, 8, 5): 1,
    })
    checker.check('maximum trajectory and transient lengths', longest == 42 and transient == 28)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
