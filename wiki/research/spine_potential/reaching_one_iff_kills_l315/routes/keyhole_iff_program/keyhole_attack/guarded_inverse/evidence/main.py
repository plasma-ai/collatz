"""Exact controls for guarded inverse construction and prefix recycling.

From the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/routes/\
keyhole_iff_program/keyhole_attack/guarded_inverse/evidence/main.py

All smaller seeds 1..492782 are checked through certified termination.
Recycling checks all prefixes of the retained terminating words and all
padding exponents in the exact height window. The later two-cycle has
no window. Exact integers/Fraction; stdlib and tools; a few seconds;
below 2 GiB; no files written. Default and --quick agree.
No finite inverse search miss or unproved termination is evidence.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply one actual shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x: int) -> int:
    """Return the exact binary run depth of a positive seed."""
    return ((x + 1) & -(x + 1)).bit_length() - 1


def replay(seed: int, word: str) -> list[int]:
    """Check a literal terminating word and return its full trajectory."""
    states = [seed]
    for bit in word:
        if bit not in '01' or states[-1] % 2 != int(bit):
            raise ValueError('false parity in a required input word')
        states.append(step(states[-1]))
    if states[-1] != 1:
        raise ValueError('a required terminating continuation is incomplete')
    return states


def pd_positions(states: list[int]) -> list[int]:
    """Find whole-future pd times on a trajectory ending at one."""
    # This is a whole-future inventory only because the final state is 1.
    # Its later cycle scores are lower by four at every full cycle.
    if states[-1] != 1:
        raise ValueError('pd calculation lacks its infinite-tail certificate')
    scores = [3 * depth(x) - 2 * i for i, x in enumerate(states)]
    maximum = scores[-1]
    result = []
    for i in reversed(range(len(scores))):
        maximum = max(maximum, scores[i])
        if scores[i] == maximum:
            result.append(i)
    return list(reversed(result))


def all_smaller_seeds(
    thresholds: dict[int, int],
) -> tuple[dict[int, int | None], int]:
    """Check all smaller seeds through termination and retain first target hits."""
    targets = list(thresholds)
    bits = {target: 1 << i for i, target in enumerate(targets)}
    first: dict[int, int | None] = dict.fromkeys(targets)
    known = {1: 0}
    count = 0
    for seed in range(1, max(thresholds.values())):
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
        mask = known[x]
        for x in reversed(path):
            mask |= bits.get(x, 0)
            known[x] = mask
        for target in targets:
            if seed < thresholds[target] and mask & bits[target]:
                if first[target] is None:
                    first[target] = seed
    return first, count


def recycled_candidates(
    n: int,
    word: str,
) -> tuple[list[tuple[int, int, int]], int, Fraction]:
    """Test every prefix and every padding exponent inside its height window."""
    endpoint = 4 * n + 1
    successes = []
    windows = 0
    ones = carry = 0
    best = Fraction(endpoint)
    for h in range(len(word) + 1):
        denominator = 3**ones
        value = endpoint << h
        best = min(best, Fraction(value - carry, denominator))
        ceiling = carry + denominator * n
        s = 0
        while value < ceiling:
            numerator = value - carry
            if numerator > 0:
                windows += 1
                if numerator % denominator == 0:
                    successes.append((h, s, numerator // denominator))
            s += 1
            value *= 2
        if h < len(word):
            bit = int(word[h])
            carry = 3**bit * carry + bit * 2**h
            ones += bit
    return successes, windows, best


def main() -> int:
    """Check the complete predecessor census and prefix-recycling controls."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    here = Path(__file__).resolve()
    root = next(p for p in here.parents if (p / 'pyproject.toml').is_file())
    local = json.loads((here.parent / 'assets' / 'controls.json').read_text())
    attack = root / (
        'wiki/research/spine_potential/reaching_one_iff_kills_l315/'
        'routes/keyhole_iff_program/keyhole_attack'
    )
    inherited = json.loads(
        (attack / 'evidence' / 'assets' / 'prefix_mergers.json').read_text()
    )
    trap = json.loads(
        (
            root / 'wiki/theory/g1_tower/L831_greedy_inverse_trap/'
            'evidence/assets/control.json'
        ).read_text()
    )
    success = local['prefix_recycling_success']
    words = {row['seed']: row['word'] for row in inherited['terminating_controls']}
    words[7] = local['small_terminal_word']
    words[trap['seed']] = trap['terminal_word']
    words[success['seed']] = success['terminal_word']
    checks.check(
        'exact control domain',
        set(words) == {7, 5871, 25839, 241663, 492783},
    )
    endpoint_words = {}
    endpoint_states = {}
    profiles_ok = True
    for n, word in words.items():
        states = replay(n, word)
        endpoint_word = '100' + word[1:]
        joined = replay(4 * n + 1, endpoint_word)
        endpoint_words[n] = endpoint_word
        endpoint_states[n] = joined
        profiles_ok &= n % 2 == 1 and joined[3:] == states[1:]
        if n in (25839, 492783):
            scores = [3 * depth(x) - 2 * i for i, x in enumerate(states)]
            first_return = 1 + scores[1:].index(max(scores[1:]))
            profiles_ok &= (
                0 in pd_positions(states)
                and depth(n) == 4
                and first_return == 5
                and depth(states[5]) == 7
            )
    checks.check(
        'complete continuations, actual joins and named pd controls',
        profiles_ok and step(1) == 2 and step(2) == 1,
    )

    thresholds = {row['endpoint']: row['seed'] for row in local['predecessor_absences']}
    thresholds[trap['endpoint']] = trap['seed']
    checks.check(
        'exact predecessor thresholds',
        thresholds == {29: 7, 103357: 25839, 1971133: 492783, 23485: 5871},
    )
    first, count = all_smaller_seeds(thresholds)
    checks.check(
        'all possible smaller seeds checked through termination',
        count == 492782,
    )
    checks.check(
        'complete absence at the three original endpoints',
        all(first[target] is None for target in (29, 103357, 1971133)),
    )
    positive_first = first[23485]
    checks.check(
        'the same census detects an available smaller predecessor',
        positive_first is not None and positive_first <= 5791,
    )

    outcomes = {n: recycled_candidates(n, word) for n, word in endpoint_words.items()}
    checks.check(
        'no recycled inverse on all prefixes of the negative controls',
        all(not outcomes[n][0] for n in (7, 5871, 25839, 492783)),
    )
    checks.check(
        'height failure and residue failure are distinguished',
        outcomes[7][1] == outcomes[5871][1] == 0
        and outcomes[5871][2] == Fraction(48074461, 6561)
        and outcomes[25839][1] > 0
        and outcomes[492783][1] > 0,
    )
    n, h, s, m = (
        success['seed'],
        success['time'],
        success['padding'],
        success['predecessor'],
    )
    prefix = endpoint_words[n][:h]
    literal_carry = 0
    for i, bit in enumerate(map(int, prefix)):
        literal_carry = 3**bit * literal_carry + bit * 2**i
    x = m
    inverse_ok = True
    for bit in prefix + '0' * s:
        inverse_ok &= x % 2 == int(bit)
        x = step(x)
    checks.check(
        'the successful record has every inverse guard and strict contraction',
        prefix == success['prefix']
        and prefix.count('1') == success['odd_count'] == 7
        and literal_carry == success['carry'] == 6049
        and (h, s, m) in outcomes[n][0]
        and inverse_ok
        and x == success['endpoint'] == 4 * n + 1
        and 0 < m < n
        and m % 3 != 0,
    )
    checks.check(
        'the successful forward record is pd on the entire future',
        h in pd_positions(endpoint_states[n])
        and endpoint_states[n][h] == success['pd_endpoint']
        and depth(endpoint_states[n][h]) == success['pd_depth'] == 5,
    )
    checks.check(
        'the later cycle has endpoints too small for any recycling window',
        all(4 * n + 1 > 2 for n in words),
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
