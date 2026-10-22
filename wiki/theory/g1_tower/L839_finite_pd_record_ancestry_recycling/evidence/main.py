"""Exact finite pd-floor, live-ancestry, and post-tape controls.

From the repository root:
uv run --no-sync python \
wiki/theory/g1_tower/L839_finite_pd_record_ancestry_recycling/evidence/main.py

Domain: the two specified L829 staircase completions, the compact
L825 terminal completion, and one exact suffix transplantation.
Every multiplication/addition row is retained without a width cutoff
in the compressed JSON assets, including the carrier origins.
Exact integers; stdlib, tools, and L838's adjacent grid helper.
Default and --quick have identical coverage. Expected runtime:
under one minute. No files are written. Finite pd decisions use
the proved whole-future score bound or an exact terminal tail.
No computation is asserted to verify H1.
"""

from __future__ import annotations

import gzip
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

GRID_HOME = (
    Path(__file__).resolve().parents[2]
    / 'L838_ordered_reset_ancestry_preservation/evidence/util'
)
sys.path.insert(0, str(GRID_HOME))

from grid import (  # noqa: E402
    completion,
    depth,
    initial_tags,
    positions,
    profile,
    reset,
    step,
    word_carry,
)

ASSETS = Path(__file__).resolve().parent / 'assets'


def cell_equations(payload: dict) -> bool:
    left = int(payload['input_hex'], 16)
    right = int(payload['addend_hex'], 16)
    carries = int(payload['carries_hex'], 16)
    output = int(payload['output_hex'], 16)
    width = payload['width']
    return (
        min(left, right, carries, output) >= 0
        and width == max(left.bit_length(), right.bit_length()) + 1
        and carries & 1 == 0
        and carries >> width == 0
        and output == left + right
        and all(
            ((left >> j) & 1) + ((right >> j) & 1) + ((carries >> j) & 1)
            == ((output >> j) & 1) + 2 * ((carries >> (j + 1)) & 1)
            for j in range(width)
        )
    )


def replay_grid(
    checks: Checker, name: str, seed: int, blocks: int, filename: str,
) -> tuple[list, list[set[int]], list[int], int]:
    stored = json.loads(gzip.decompress((ASSETS / filename).read_bytes()))
    core = (seed + 1) >> depth(seed)
    checks.check(
        f'{name}: retained initial integer and all origin positions',
        int(stored['seed_hex'], 16) == seed
        and int(stored['initial_core_hex'], 16) == core
        and stored['initial_origin_positions'] == positions(core)
        and stored['initial_origin_width'] == core.bit_length()
        and len(stored['resets']) == blocks,
    )
    tags = initial_tags(core)
    original_mask = (1 << core.bit_length()) - 1
    next_label = core.bit_length()
    value = seed
    events = []
    roots = []
    counts = []
    used: set[int] = set()
    exact = cells = guards = preservation = True
    for retained in stored['resets']:
        old_value = value
        value, tags, next_label, event = reset(value, tags, next_label)
        events.append(event)
        exact &= event.payload() == retained
        cells &= all(cell_equations(row) for row in retained['rows'])
        preservation &= (
            event.outgoing_tags == event.incoming_tags | event.carrier_tags
            and (
                event.forced_tags | event.product_unit_tags | event.carrier_tags
            ) & ~event.quotient_unit_tags == 0
        )
        for _ in range(event.d):
            guards &= old_value % 2 == 1
            old_value = step(old_value)
        for _ in range(event.g):
            guards &= old_value % 2 == 0
            old_value = step(old_value)
        guards &= old_value == value and value % 2 == 1
        touched = set(positions(event.forced_tags & original_mask))
        roots.append(touched)
        used |= touched
        counts.append(len(used))
    checks.check(f'{name}: every retained full row and boundary matches', exact)
    checks.check(f'{name}: every stored cell and upper flush is exact', cells)
    checks.check(f'{name}: all run and even-gap guards are actual', guards)
    checks.check(f'{name}: complete label preservation and unit transport', preservation)
    return events, roots, counts, value


def check_profile(checks: Checker, data: dict) -> tuple[int, str, list[int]]:
    a, count = data['a'], data['runs']
    name = f'profile {a},{count}'
    word = '0'.join('1' * (5 * (a + i)) for i in range(count))
    seed = int(data['seed_hex'], 16)
    ones, length = word.count('1'), len(word)
    padding = 3 * ones
    checks.check(
        f'{name}: exact positive completion',
        seed == completion(word)
        and seed > 0 and seed % 2 == 1
        and seed.bit_length() == data['seed_bits']
        and ones == data['ones'] and length == data['word_length'],
    )
    values = []
    value = seed
    guards = True
    for bit in word + '0' * padding:
        values.append(value)
        guards &= value % 2 == int(bit)
        value = step(value)
    endpoint = value
    checks.check(f'{name}: every prescribed parity including the padding', guards)
    checks.check(
        f'{name}: endpoint inequality bounding the entire unknown future',
        1 <= endpoint <= 3**ones
        and endpoint * (1 << (length + padding)) == 3**ones * seed + word_carry(word)
        and (endpoint + 1)**3 < 1 << (2 * padding)
        and 27 < 32,
    )
    ds, pd = profile(word)
    actual_depths = [depth(x) for x in values[:length + 1]]
    checks.check(f'{name}: actual depth profile', actual_depths == ds)
    p, q = data['p'], data['q']
    between = [j for j in pd if p < j <= q]
    checks.check(
        f'{name}: exact increasing pd floor on the marked interval',
        p in pd and q in pd and bool(between)
        and ds[p] == data['depth_p'] < data['depth_q'] == ds[q]
        and min(ds[j] for j in between) == ds[q]
        and length in pd and ds[length] == 0,
    )
    events, roots, counts, _ = replay_grid(
        checks, name, seed, count - 1, data['grid_asset'],
    )
    marked = data['marked_reset']
    earlier = set().union(*roots[:marked])
    checks.check(
        f'{name}: same initial root set, no fresh root at the marked reset',
        roots[marked] == earlier == set(data['marked_origins'])
        and counts == data['cumulative_counts'],
    )
    starts = [0]
    for event in events:
        starts.append(starts[-1] + event.d + event.g)
    checks.check(
        f'{name}: marked pair crosses precisely the certified reset',
        starts[marked] <= p < starts[marked + 1] <= q < starts[marked + 2],
    )
    return seed, word, values


def check_deletion(checks: Checker, data: dict, seed: int) -> None:
    original_core = (seed + 1) >> depth(seed)
    position, bit = data['initial_core_position'], data['seed_position']
    altered = seed - (1 << bit)
    checks.check(
        'deletion: an actual initial one bit is removed',
        altered > 0 and original_core >> position & 1 == 1
        and bit == depth(seed) + position,
    )
    left, right = seed, altered
    first = None
    for j in range(bit + 1):
        if left % 2 != right % 2:
            first = j
            break
        left, right = step(left), step(right)
    checks.check(
        'deletion: first changed parity is exactly time 109 inside the pd interval',
        first == data['first_parity_difference'] == bit == 109
        and 105 < first < 143,
    )


def check_terminal(checks: Checker, data: dict) -> None:
    d, b, h = data['d'], data['b'], data['h']
    length, ones = d + b + 1, d + b
    carry = 3**ones + (1 << d) * 3**b - (1 << length)
    numerator = (1 << (length + h)) - carry
    seed, remainder = divmod(numerator, 3**ones)
    checks.check(
        'terminal: the retained L825 parameters define the exact positive seed',
        (d, b, h, carry) == (4, 7, 5103, data['C'])
        and carry == 208043 and remainder == 0 and seed > 0,
    )
    _, _, _, final = replay_grid(checks, 'terminal', seed, 2, data['grid_asset'])
    checks.check('terminal: complete second reset reaches the unit cycle', final == 1)
    word = '1' * d + '0' + '1' * b + '0' * h
    value = seed
    guards = True
    scores = []
    for j, bit in enumerate(word):
        scores.append(3 * depth(value) - 2 * j)
        guards &= value % 2 == int(bit)
        value = step(value)
    scores.append(3 * depth(value) - 2 * len(word))
    peak_after_first = max(range(1, len(scores)), key=lambda j: scores[j])
    checks.check(
        'terminal: full word and eventual cycle certify the selected pd return',
        guards and value == 1 and step(1) == 2 and step(2) == 1
        and max(scores) == scores[0] and peak_after_first == d + 1,
    )


def check_transplant(
    checks: Checker, data: dict, source_seed: int, source_values: list[int],
) -> None:
    skip = data['skip']
    target = source_values[skip]
    seed = int(data['seed_hex'], 16)
    x = target
    exponents = data['inverse_exponents']
    inverse_ok = target % 2 == 1 and target % 3 != 0
    least_ok = True
    for e in exponents:
        admissible = [
            f for f in range(2, 8)
            if ((1 << f) * x - 1) % 3 == 0
            and ((1 << f) * x - 1) % 9 != 0
        ]
        least_ok &= bool(admissible) and e == min(admissible)
        numerator = (1 << e) * x - 1
        predecessor, remainder = divmod(numerator, 3)
        inverse_ok &= (
            2 <= e <= 7 and remainder == 0
            and predecessor > 0 and predecessor % 2 == 1
            and predecessor % 3 != 0 and depth(predecessor) == 1
        )
        x = predecessor
    checks.check(
        'transplant: every backward exponent is the least admissible choice',
        least_ok and len(exponents) == 539,
    )
    clock = sum(exponents)
    checks.check(
        'transplant: exact coprime backward blocks and finite bit-support bound',
        inverse_ok and x == seed and int(data['target_hex'], 16) == target
        and 3**len(exponents) > target and seed < 1 << clock
        and len(exponents) == data['blocks'] == 539
        and clock == data['time'] == 1608
        and seed.bit_length() == data['seed_bits'] == 1608
        and skip == 16 and source_seed > 0,
    )
    events, roots, counts, _ = replay_grid(
        checks, 'transplant grid', seed, data['grid_blocks'], data['grid_asset'],
    )
    endpoint = events[len(exponents) - 1]
    actual_target = (endpoint.next_core << endpoint.D) - 1
    p, q = clock + 105 - skip, clock + 143 - skip
    checks.check(
        'transplant: the same certified pd interval lies beyond all seed bits',
        actual_target == target and p == data['p'] == 1697
        and q == data['q'] == 1735 and p >= seed.bit_length()
        and all((seed >> k) & 1 == 0 for k in range(p, q + 1)),
    )
    earlier = set().union(*roots[:539])
    checks.check(
        'transplant: two consecutive resets recycle exactly the same bounded set',
        data['grid_blocks'] == len(exponents) + 5 == 544
        and earlier == roots[539] == roots[540] == set(data['recycled_origins'])
        and len(earlier) == 687 and max(earlier) == 1369
        and counts[538:] == data['profile_cumulative_counts']
        == [687, 687, 687, 707, 707, 730]
        and max(i for i in range(539) if i == 0 or counts[i] > counts[i - 1])
        == data['last_new_reset_before_plateau'] == 537,
    )
    word = '0'.join('1' * (5 * (3 + i)) for i in range(7))
    ds, pd = profile(word)
    source_times = [21, 44, 72]
    shifted = [clock + j - skip for j in source_times]
    pair_ok = all(
        p in pd and q in pd and ds[p] < ds[q]
        and min(ds[j] for j in pd if p < j <= q) == ds[q]
        for p, q in zip(source_times, source_times[1:])
    )
    checks.check(
        'transplant: the two recycled resets cross successive certified pd floors',
        pair_ok and shifted == data['repeated_pd_times'] == [1613, 1636, 1664]
        and [ds[j] for j in source_times] == data['repeated_pd_depths'] == [15, 18, 21]
        and clock < shifted[0] < 1629 < shifted[1] < 1655 < shifted[2]
        and [events[i].d for i in [539, 540]] == [20, 25]
        and [events[i].g for i in [539, 540]] == [1, 1]
        and clock + len(word) - skip == 1808,
    )


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    data = json.loads((ASSETS / 'controls.json').read_text())
    checks.check(
        'the two specified profile controls are both present',
        [(r['a'], r['runs'], r['marked_reset'], r['p'], r['q'])
         for r in data['profiles']]
        == [(3, 7, 4, 105, 143), (10, 10, 7, 493, 581)],
    )
    results = [check_profile(checks, row) for row in data['profiles']]
    checks.check(
        'declared root counts and extrema, and the missing deletion origin',
        len(data['profiles'][0]['marked_origins']) == 45
        and max(data['profiles'][0]['marked_origins']) == 74
        and 94 not in data['profiles'][0]['marked_origins']
        and len(data['profiles'][1]['marked_origins']) == 151
        and max(data['profiles'][1]['marked_origins']) == 304,
    )
    check_deletion(checks, data['deletion'], results[0][0])
    check_terminal(checks, data['terminal'])
    check_transplant(checks, data['transplant'], results[0][0], results[0][2])
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
