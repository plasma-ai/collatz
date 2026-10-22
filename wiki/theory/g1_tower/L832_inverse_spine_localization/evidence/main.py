"""Check exact inverse-spine localization and its ternary anchor controls.

From the repository root:
uv run --no-sync python \
wiki/theory/g1_tower/L832_inverse_spine_localization/evidence/main.py

Standard library and tools only. Reads assets/controls.json, writes nothing.
Exact inverse enumeration is checked against independent forward iteration
on the stated finite domains. All integer guards, signed shadows, height
bounds and the predecessor-set equality are checked. Natural completion
controls include a whole-future pd certificate, not a finite H1 test.
The all-parameter conclusions rest on the written proof.

Default and --quick have identical coverage. Expected runtime below thirty
seconds and memory below 1 GiB. Explicit failures remain nonzero under -O.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from itertools import pairwise
from pathlib import Path
from typing import Any

from tools import Checker, evidence_parser


def require(ok: bool, label: str) -> None:
    """Reject a failed obligation without relying on Python assertions."""
    if not ok:
        raise ValueError(label)


def valuation(n: int, p: int) -> int:
    """Return a prime valuation at a positive integer."""
    require(n > 0, 'positive valuation input')
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def step(n: int) -> int:
    """Apply the literal shortcut map."""
    require(n > 0, 'positive shortcut input')
    return (3 * n + 1) // 2 if n % 2 else n // 2


def accelerated(n: int) -> int:
    """Apply the exact positive odd map U."""
    require(n > 0 and n % 2 == 1, 'positive odd accelerated input')
    numerator = 3 * n + 1
    return numerator >> valuation(numerator, 2)


def height_floor(y: int, target: int) -> int:
    """Find r0 with integer arithmetic only."""
    require(3 <= target <= y and target % 2 == y % 2 == 1, 'target domain')
    r, left, right = 0, target - 1, y + 1
    while left < right:
        r += 1
        left *= 3
        right *= 2
    return r


def prefix_window(s: int) -> int:
    """Compute the exact finite H_s, stopping at its first failed inequality."""
    require(s >= 0, 'nonnegative height excess')
    h = 1
    while 3 * 2 ** (2 * h + s) < 2 * 3 ** (h + s):
        h += 1
    return h - 1


def inverse_paths(
    x: int, k: int, target: int
) -> Iterator[tuple[tuple[int, ...], tuple[int, ...]]]:
    """Enumerate every k-step path ending below target, with a proved bound.

    A next exponent b can contribute only if the geometric lower bound
    on its remaining k-1 steps is at most target-1. This yields
    2^(b+k-1)*x+2^k <= 3^k*(target-1), an increasing bound in b.
    Large intermediate values are allowed; there is no orbit-maximum cap.
    """
    require(x > 0 and x % 2 == 1 and k >= 0, 'inverse search domain')
    if k == 0:
        if x < target:
            yield (), (x,)
        return
    limit = 3**k * (target - 1)
    if 2**k * (x + 1) > limit:
        return
    b = 1
    while 2 ** (b + k - 1) * x + 2**k <= limit:
        numerator = 2**b * x - 1
        if numerator % 3 == 0:
            z = numerator // 3
            if z > 0:
                for word, states in inverse_paths(z, k - 1, target):
                    yield (b, *word), (x, *states)
        b += 1


def forward_join_sets(target: int, maximum: int) -> list[dict[int, set[int]]]:
    """Enumerate bounded seeds directly forward, independently of the search."""
    result: list[dict[int, set[int]]] = [{} for _ in range(maximum + 1)]
    for m in range(1, target, 2):
        z = m
        for k in range(maximum + 1):
            result[k].setdefault(z, set()).add(m)
            z = accelerated(z)
    return result


def inspect_path(
    y: int, d: int, target: int, word: tuple[int, ...], states: tuple[int, ...]
) -> tuple[int, int]:
    """Check all guards and localization inequalities for one actual join."""
    require(1 <= d < valuation(y + 1, 2), 'odd spine domain')
    require(len(states) == len(word) + 1, 'path lengths')
    require(states[0] == 3**d * ((y + 1) // 2**d) - 1, 'actual endpoint')
    require(0 < states[-1] < target, 'original seed bound')
    for i, b in enumerate(word):
        require(b >= 1, 'positive inverse exponent')
        require(3 * states[i + 1] + 1 == 2**b * states[i], 'literal carrier')
        require(states[i + 1] > 0 and states[i + 1] % 2 == 1, 'integer odd guard')
        require(accelerated(states[i + 1]) == states[i], 'exact accelerated guard')
    r = len(word) - d
    r0 = height_floor(y, target)
    require(r >= r0, 'necessary extra inverse depth')
    q, total, shadows = 1, 0, []
    u = (y + 1) // 2**d
    for i, b in enumerate(word[:d], 1):
        numerator = 2**b * q + 1
        require(numerator % 3 == 0, 'positive signed shadow guard')
        previous = q
        q = numerator // 3
        total += b
        require(states[i] == 2**total * 3 ** (d - i) * u - q, 'signed identity')
        require(q > 0 and q % 2 == 1 and q <= 2 ** (total - i), 'shadow range')
        require((3 * q - 1) >> valuation(3 * q - 1, 2) == previous, 'negative map')
        shadows.append(q)
    surplus = total - d
    eta = 2**surplus - q
    require(states[d] == 2**surplus * y + eta, 'boundary state')
    departure = next((i for i, b in enumerate(word[:d]) if b > 1), None)
    h = 0 if departure is None else d - departure
    if departure is None:
        require(surplus == eta == 0 and states[d] == y, 'unchanged spine')
    else:
        tail = shadows[departure:]
        require(len(set(tail)) == h and min(tail) >= 3, 'distinct shadow states')
        require(h <= 2 ** (surplus - 1) - 1, 'shadow counting inequality')
        product = 1
        denominator = 1
        for value in tail:
            product *= 3 * value - 1
            denominator *= value
        require(2 ** (surplus + h) * denominator == q * product, 'product identity')
        require(2**surplus * 3**h >= 3 * 4**h, 'product lower bound')
        require(2**r * (2**surplus * y + 2) <= 3**r * (target - 1), 'full height')
        require(
            2 ** (r + 1) * (y * (h + 1) + 1) <= 3**r * (target - 1),
            'counting height bound',
        )
        require(2 ** (surplus + r - r0) < 2 * 3 ** (r - r0), 'surplus budget')
        require(h <= prefix_window(r - r0), 'linear localization window')
    shortened_endpoint = y
    for _ in range(h):
        shortened_endpoint = step(shortened_endpoint)
    require(states[d - h] == shortened_endpoint, 'stripped path endpoint')
    require(r > max(valuation(y, 3), valuation(y - 1, 3)), 'both ternary anchors')
    return h, surplus


def finite_set_checks() -> tuple[int, int, int]:
    """Compare exact predecessor sets on D=1..6 and even u=2..32."""
    cases = successes = departures = 0
    for d in range(1, 7):
        for u in range(2, 33, 2):
            y, x = 2**d * u - 1, 3**d * u - 1
            endpoints = [y]
            for _ in range(d):
                endpoints.append(step(endpoints[-1]))
            for target in {y, max(3, 2 * (y // 4) + 1)}:
                r0 = height_floor(y, target)
                sets = forward_join_sets(target, d + r0 + 7)
                for k in range(d + r0):
                    require(not sets[k].get(x, set()), 'all depths below r0 excluded')
                for r in range(r0, r0 + 8):
                    paths = list(inverse_paths(x, d + r, target))
                    actual = {states[-1] for _, states in paths}
                    require(
                        actual == sets[d + r].get(x, set()), 'inverse versus forward'
                    )
                    shortened: set[int] = set()
                    for h in range(min(d, prefix_window(r - r0)) + 1):
                        shortened.update(sets[h + r].get(endpoints[h], set()))
                    require(
                        actual == shortened, 'exact localized predecessor-set equality'
                    )
                    for word, states in paths:
                        h, _ = inspect_path(y, d, target, word, states)
                        successes += 1
                        departures += h > 0
                    cases += 1
    require(successes > 0 and departures > 0, 'nonvacuous path coverage')
    return cases, successes, departures


def anchor_checks() -> int:
    """Test the two residue barriers on every eligible y<=511."""
    cases = 0
    for y in range(3, 512, 2):
        maximum_r = max(valuation(y, 3), valuation(y - 1, 3))
        dmax = valuation(y + 1, 2) - 1
        if dmax < 1:
            continue
        sets = forward_join_sets(y, dmax + maximum_r)
        for d in range(1, dmax + 1):
            x = 3**d * ((y + 1) // 2**d) - 1
            for r in range(maximum_r + 1):
                require(not sets[d + r].get(x, set()), 'ternary anchor depth exclusion')
                cases += 1
    return cases


def completion_checks(data: dict[str, Any]) -> int:
    """Replay ternary-prescribed natural words and their entire-future bound."""
    cases = 0
    for row in data['completions']:
        word, a, residue = row['word'], row['A'], row['residue']
        y, d = row['seed'], row['D']
        carry, ones = 0, 0
        for i, bit in enumerate(word):
            require(bit in (0, 1), 'Boolean prescribed word')
            carry = 3**bit * carry + bit * 2**i
            ones += bit
        require(word[0] == 1 and ones >= 3, 'L830 hypotheses')
        padding = 3 * (ones + a)
        modulus = 2 ** (len(word) + padding)
        binary = -carry * pow(3**ones, -1, modulus) % modulus
        expected = binary + modulus * (
            (residue - binary) * pow(modulus, -1, 3**a) % 3**a
        )
        require(y == expected and y % 3**a == residue, 'literal CRT representative')
        require(padding == row['padding'], 'completion padding')
        z, states = y, []
        for bit in word + [0] * padding:
            states.append(z)
            require(z % 2 == bit, 'actual completion branch')
            z = step(z)
        require(z == row['endpoint'] and 1 <= z <= 3 ** (ones + a), 'endpoint bound')
        require(8 * 27 ** (ones + a) < 64 ** (ones + a), 'whole-future certificate')
        require((z + 1) ** 3 < 2 ** (2 * padding), 'strict score below first zero')
        scores = [3 * valuation(t + 1, 2) - 2 * i for i, t in enumerate(states)]
        for i in range(len(word) + 1):
            run = 0
            while i + run < len(word) and word[i + run] == 1:
                run += 1
            require(valuation(states[i] + 1, 2) == run, 'literal run depth')
            if i < len(word) and word[i] == 1 and (i == 0 or word[i - 1] == 0):
                require(scores[i] == max(scores[i:]), 'prescribed full-future pd start')
        require(d + 1 == valuation(y + 1, 2) and y >= 5, 'deep control spine')
        require(height_floor(y, y) == 1, 'self-target height floor')
        require(valuation(y - residue, 3) >= a, 'anchor depth exceeds fixed overhead')
        cases += 1
    require(
        {row['residue'] for row in data['completions']} == {0, 1}, 'both anchor classes'
    )
    return cases


def actual_join_checks(data: dict[str, Any]) -> None:
    """Replay two nontrivial joins and the complete future of their pd source."""
    record = data['actual_control']
    orbit = record['orbit']
    require(orbit[0] == record['seed'] == 111, 'actual pd control seed')
    require(len(set(orbit)) == len(orbit), 'first repeated control state')
    for left, right in pairwise(orbit):
        require(step(left) == right, 'actual full control trajectory')
    require(step(orbit[-1]) == record['repeated'], 'cycle closure')
    cycle = orbit[record['cycle_entry'] :]
    require(
        cycle[0] == record['repeated'] and set(cycle) == {1, 2},
        'literal terminal cycle',
    )
    scores = [3 * valuation(z + 1, 2) - 2 * i for i, z in enumerate(orbit)]
    require(record['initial_pd'] and scores[0] == max(scores), 'whole-future pd at 111')
    # Each repetition lowers every score by twice the positive cycle length.
    for row in data['joins']:
        y, d, target = row['y'], row['D'], row['N']
        z = 3**d * ((y + 1) // 2**d) - 1
        states = [z]
        for b in row['word']:
            numerator = 2**b * z - 1
            require(numerator % 3 == 0, 'witness inverse guard')
            z = numerator // 3
            states.append(z)
        require(z == row['m'], 'named smaller predecessor')
        h, surplus = inspect_path(y, d, target, tuple(row['word']), tuple(states))
        require((h, surplus) == (row['h'], row['surplus']), 'nontrivial witness shadow')


def main() -> int:
    """Run all declared evidence; a failed obligation exits nonzero."""
    evidence_parser(__doc__).parse_args()
    data = json.loads((Path(__file__).parent / 'assets' / 'controls.json').read_text())
    checker = Checker()
    for s in range(41):
        h = prefix_window(s)
        require(h == 0 if s <= 1 else 2 * h < 3 * (s - 1), 'linear window bound')
    checker.check('integer localization windows at excess 0 through 40', True)
    cases, successes, departures = finite_set_checks()
    checker.check(
        'independent forward and inverse predecessor sets and signed identities', True
    )
    anchors = anchor_checks()
    checker.check(
        'zero and unit ternary anchors on all eligible odd sources through 511', True
    )
    completions = completion_checks(data)
    checker.check(
        'natural ternary-prescribed profiles with whole-future pd certificates', True
    )
    actual_join_checks(data)
    checker.check('two actual off-spine joins and the complete pd source future', True)
    print(
        f'coverage: {cases} set comparisons, {successes} successful paths, '
        f'{departures} departures, {anchors} anchor cases, {completions} completions'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
