"""Exact complete control for the greedy inverse policy.

From the repository root:
uv run --no-sync python \
wiki/theory/g1_tower/L831_greedy_inverse_trap/evidence/main.py

Exact integers; stdlib and tools. Default and --quick agree. A few
seconds or less; no files written. Every smaller seed 1..5870 is
checked to reach the known cycle while avoiding the trap. The
height closure is complete below 125252, at every inverse depth.
"""

from __future__ import annotations

import json
from pathlib import Path

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply one actual shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x: int) -> int:
    """Return the exact binary run depth of a positive seed."""
    return ((x + 1) & -(x + 1)).bit_length() - 1


def replay(seed: int, word: str) -> list[int]:
    """Check every literal branch and return its full trajectory."""
    states = [seed]
    for bit in word:
        if bit not in '01' or states[-1] % 2 != int(bit):
            raise ValueError('a retained word has a false parity guard')
        states.append(step(states[-1]))
    return states


def greedy(y: int) -> int:
    """Take the least exponent giving an odd ternary-unit predecessor."""
    for k in range(1, 7):
        z, remainder = divmod((y << k) - 1, 3)
        if not remainder and z % 3:
            return z
    raise ValueError('no admissible class at a purported ternary unit')


def height_closure(endpoint: int, ceiling: int) -> set[int]:
    """Enumerate every odd predecessor reachable below a full-path ceiling."""
    seen: set[int] = set()
    todo = [endpoint]
    while todo:
        y = todo.pop()
        if y in seen:
            continue
        seen.add(y)
        if y % 3 == 0:
            continue
        k = 1
        while (y << (k - 1)) <= ceiling:
            z, remainder = divmod((y << k) - 1, 3)
            if not remainder:
                todo.append(z)
            k += 1
    return seen


def complete_small_seed_check(limit: int, target: int) -> tuple[bool, int]:
    """Verify termination and target avoidance for every seed below the limit."""
    # Each cached value has a verified finite path to 1. The Boolean says
    # whether that full path contains target. This never assumes Collatz.
    known = {1: False}
    avoiding = True
    count = 0
    for seed in range(1, limit):
        count += 1
        x = seed
        path = []
        local: set[int] = set()
        while x not in known:
            if x in local or len(path) >= 10000:
                raise ValueError('a required terminating trajectory is unfinished')
            local.add(x)
            path.append(x)
            x = step(x)
        hit = known[x]
        for x in reversed(path):
            hit = hit or x == target
            known[x] = hit
        avoiding &= not hit
    return avoiding, count


def main() -> int:
    """Check the control, exact peak barrier, and complete greedy trap."""
    evidence_parser(__doc__).parse_args()
    data = json.loads((Path(__file__).parent / 'assets' / 'control.json').read_text())
    checks = Checker()
    n, endpoint = data['seed'], data['endpoint']
    checks.check(
        'specified seed and guarded endpoint', n == 5871 and endpoint == 4 * n + 1
    )
    states = replay(n, data['terminal_word'])
    scores = [3 * depth(x) - 2 * i for i, x in enumerate(states)]
    pd = [i for i, score in enumerate(scores) if score == max(scores[i:])]
    checks.check(
        'termination and the exact later cycle',
        len(states) == 55 and states[-1] == 1 and step(1) == 2 and step(2) == 1,
    )
    checks.check(
        'initial hypotheses and whole-future pd inventory',
        depth(n) == 4
        and n % 3 == 0
        and data['terminal_word'].startswith('111101')
        and pd == data['pd_times']
        and 0 in pd,
    )
    endpoint_word = '100' + data['terminal_word'][1:]
    endpoint_states = replay(endpoint, endpoint_word)
    checks.check(
        'actual merger, termination and entire forward maximum',
        endpoint_states[3] == states[1]
        and endpoint_states[-1] == 1
        and len(endpoint_states) == 57
        and max(endpoint_states) == data['forward_peak'] == 75248,
    )

    y, exponent_sum, carry, inverse_word = endpoint, 0, 0, ''
    guards = True
    for a, k in enumerate(data['inverse_exponents']):
        z, remainder = divmod((y << k) - 1, 3)
        guards &= remainder == 0 and z > 0 and z % 2 == 1 and z % 3 != 0
        block = '1' + '0' * (k - 1)
        guards &= replay(z, block)[-1] == y
        carry = (carry << k) + 3**a
        exponent_sum += k
        inverse_word = block + inverse_word
        y = z
    inverse_states = replay(y, inverse_word)
    checks.check(
        'all inverse guards and contraction relative to n',
        guards and y == data['inverse_predecessor'] == 5791 and 0 < y < n,
    )
    checks.check(
        'ordered carry and the actual complete forward word',
        len(data['inverse_exponents']) == 12
        and exponent_sum == 17
        and carry == 651089
        and 3**12 * y == 2**17 * endpoint - carry
        and inverse_states[-1] == endpoint
        and max(inverse_states) == data['inverse_peak'] == 125252,
    )
    closure = height_closure(endpoint, data['barrier_ceiling'])
    checks.check(
        'complete lower-peak closure excludes every smaller seed',
        data['barrier_ceiling'] == 125251
        and sorted(closure) == data['barrier_odd_states']
        and min(closure) >= n,
    )
    prefix = [endpoint]
    for _ in range(2):
        prefix.append(greedy(prefix[-1]))
    checks.check('greedy enters the exact trap', prefix == data['greedy_prefix'])
    avoiding, count = complete_small_seed_check(n, prefix[-1])
    checks.check(
        'every possible smaller seed terminates without visiting the trap',
        avoiding and count == 5870,
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
