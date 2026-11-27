# evidence: entry
"""Replay the complete binary denominator census through length twenty.

Run from the repository root with uv run --no-sync python -O and this path.
Default and --quick both enumerate every positive-conductor binary word
with K<A<2K and K<=20. Exact targets in assets/binary_targets.json were
found by denominator classification and positive-word search; this program
checks their values and completeness independently of that search.
This finite computation does not prove the unbounded binary conjecture.
Dependencies are the Python standard library and the repository tools
package. The full exact-integer replay normally takes under five seconds
and uses far less than 1 GiB.
"""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(ok: bool, label: str) -> None:
    """Preserve mathematical failures under optimized Python."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def data(word: tuple[int, ...]) -> tuple[int, int, int, int]:
    """Return length, sum, affine numerator, and conductor."""
    n, total = 0, 0
    for exponent in word:
        n, total = 3 * n + 2**total, total + exponent
    return len(word), total, n, 2**total - 3 ** len(word)


def classes(k: int, total: int) -> set[int]:
    """Enumerate all binary words with exactly total-k letters two."""
    found: set[int] = set()
    conductor = 2**total - 3**k

    def visit(j: int, partial: int, numerator: int, left: int) -> None:
        if left < 0 or left > k - j:
            return
        if j == k:
            found.add(gcd(numerator, conductor))
            return
        next_numerator = 3 * numerator + 2**partial
        if k - j > left:
            visit(j + 1, partial + 1, next_numerator, left)
        if left:
            visit(j + 1, partial + 2, next_numerator, left - 1)

    visit(0, 0, 0, total - k)
    return found


def main() -> int:
    """Check complete parameter coverage and one exact target per gcd class."""
    evidence_parser(__doc__).parse_args()
    path = Path(__file__).parent / 'assets' / 'binary_targets.json'
    rows = json.loads(path.read_text())
    expected = {
        (k, total)
        for k in range(2, 21)
        for total in range(k + 1, 2 * k)
        if 2**total > 3**k
    }
    require(len(rows) == len(expected) == 77, 'complete parameter cell count')
    require(
        {(r['K'], r['A']) for r in rows} == expected, 'every admissible parameter cell'
    )
    count = 0
    for row in rows:
        k, total = row['K'], row['A']
        entries = row['classes']
        actual = classes(k, total)
        require({c['g'] for c in entries} == actual, 'every binary denominator class')
        require(len(entries) == len(actual), 'no duplicate denominator class')
        for entry in entries:
            g = entry['g']
            source, target = tuple(entry['source']), tuple(entry['target'])
            require(all(a in (1, 2) for a in source), 'literal binary source')
            ks, a_s, n, d = data(source)
            require((ks, a_s) == (k, total) and gcd(n, d) == g, 'exact source class')
            require(
                all(isinstance(a, int) and a > 0 for a in target),
                'positive target letters',
            )
            kt, a_t, nt, dt = data(target)
            require((kt, a_t, dt) == (k, total, d), 'same presented target totals')
            require(
                max(target) >= 3 and nt % g == 0, 'literal nonbinary denominator target'
            )
            require(
                sum(a > 1 for a in target) < total - k, 'strict presented exit saving'
            )
            count += 1
    require(count == 206, 'complete target witness count')
    require(data((2, 2))[2:] == (7, 7), 'excluded trivial repeated source')
    require(
        [data(w)[2] for w in ((1, 3), (3, 1))] == [5, 11],
        'unqualified conjecture counterexample',
    )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
