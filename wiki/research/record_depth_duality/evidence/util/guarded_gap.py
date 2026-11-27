"""First tests of the exact two-input gap dynamics, not an endpoint census."""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

from .guarded_cf import complete_map, direct, driver, factors
from .guarded_order import OrderedMap
from .native import require


def gap_step(delta, e):
    if e == 1:
        return None if delta % 3 else 2 * delta // 3
    require(e == 2, 'e == 2')
    return (4 * delta + 1) // 3


def pair_count(delta, word):
    multiplicity = 1
    for e in word:
        if e == 1:
            if delta % 3:
                return 0
            delta = 2 * delta // 3
        else:
            if delta % 3 == 0:
                multiplicity *= 2
            delta = (4 * delta + 1) // 3
    return multiplicity


def run():
    checked = 0
    examples = []
    for sign in (1, -1):
        for q in (2, 5, 12):
            word = driver(3, q)
            whole = OrderedMap.from_full(complete_map(3, word), sign, True)
            endpoints = whole.inputs + [whole.inputs[0] + whole.Q]
            for x, y in zip(endpoints, endpoints[1:]):
                u, v = (4 * x - sign * 5) // 9, (4 * y - sign * 5) // 9
                delta = v - u
                xs, ys = direct(3, sign, u, word)[0], direct(3, sign, v, word)[0]
                trace = [delta]
                for e in word:
                    delta = gap_step(delta, e)
                    require(delta is not None, 'delta is not None')
                    trace.append(delta)
                require(
                    trace == [b - a for a, b in zip(xs, ys)],
                    'trace == [b-a for a, b in zip(xs, ys)]',
                )
                checked += 1
            j = min(
                range(len(endpoints) - 1), key=lambda i: endpoints[i + 1] - endpoints[i]
            )
            examples.append(
                dict(
                    sign=sign,
                    q=q,
                    nearest_pair=endpoints[j : j + 2],
                    input_gap=endpoints[j + 1] - endpoints[j],
                )
            )
    # The same gap at multiplier five need not have a unique image.
    five = []
    for x, y in ((2, 3), (3, 4)):
        xx, yy = direct(5, 1, x, (3,))[0][-1], direct(5, 1, y, (3,))[0][-1]
        five.append(
            dict(inputs=[x, y], outputs=[xx, yy], gap_in=y - x, gap_out=yy - xx)
        )
    require(
        [r['gap_out'] for r in five] == [1, 2], "[r['gap_out'] for r in five] == [1, 2]"
    )

    # Exact autocorrelation. For an original endpoint shift 9*h the
    # block-entrance gap is 4*h. Every accepted A step fixes one digit;
    # a B step leaves two choices exactly when the gap is 0 modulo 3.
    correlations_checked = 0
    for sign in (1, -1):
        for q in (1, 2, 5, 12):
            word = driver(3, q)
            whole = OrderedMap.from_full(complete_map(3, word), sign, True)
            exact = Counter(
                (y - x) % whole.Q for x in whole.inputs for y in whole.inputs
            )
            shifts = set(exact)
            if q <= 5:
                shifts.update(range(whole.Q))
            else:
                shifts.update(range(0, 4609, 9))
            for shift in shifts:
                predicted = 0 if shift % 9 else pair_count(4 * (shift // 9), word)
                require(
                    predicted == exact[shift], (sign, q, shift, predicted, exact[shift])
                )
                correlations_checked += 1

    # A cheap first test of the proposed gap-survival question. The finite
    # maximum does not establish an eventual logarithmic bound, and this
    # translated-pair condition does not anchor either member near zero.
    word = driver(3, 120)
    records = []
    for d0 in range(1, 2049):
        delta = d0
        survived = 0
        for e in word:
            next_value = gap_step(delta, e)
            if next_value is None:
                break
            delta = next_value
            survived += 1
        records.append((survived, d0, delta))
    require(
        max(row[0] for row in records) < len(word),
        'max(row[0] for row in records) < len(word)',
    )
    best = max(row[0] for row in records)
    # The window-pigeonhole supplier needs every starting rotation phase.
    # Enumerating all 121 exact phase cells covers all 120-letter drivers;
    # there is no floating-point approximation of a phase boundary here.
    phase_best = []
    global_best = -1
    for left, right, factor in factors(3, 120):
        for d0 in range(1, 2049):
            delta, length = d0, 0
            for e in factor:
                nxt = gap_step(delta, e)
                if nxt is None:
                    break
                delta = nxt
                length += 1
            if length > global_best:
                global_best, phase_best = length, []
            if length == global_best:
                phase_best.append(
                    dict(
                        input=d0,
                        survived=length,
                        end=delta,
                        phase_interval=[str(left), str(right)],
                        word=factor[: length + 1],
                    )
                )
    require(
        global_best == 21 and best == 12, 'all-phase and initial-phase finite maxima'
    )
    # The conditional supplier uses repeated driver factors along one
    # literal path, rather than independently choosing two endpoints.
    old = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets' / 'expected.json').read_text()
    )['blocks']
    bridge_checks = 0
    for sign in (1, -1):
        for q in (12, 20, 30):
            row = old['3'][q]
            endpoint = row[
                'minimum_plus_endpoint'
                if sign == 1
                else 'minimum_minus_literal_endpoint'
            ]
            z0 = (4 * endpoint - sign * 5) // 9
            word = driver(3, q)
            states = direct(3, sign, z0, word)[0]
            require(
                len(set(states)) == len(states) and max(states) < endpoint,
                'len(set(states)) == len(states) and max(states) < endpoint',
            )
            for k in range(1, (q - 1) // 2 + 1):
                seen, repeat = {}, None
                for i in range(q - k + 1):
                    factor = word[i : i + k]
                    if factor in seen:
                        repeat = seen[factor], i, factor
                        break
                    seen[factor] = i
                require(repeat is not None, 'repeat is not None')
                i, j, factor = repeat
                delta = abs(states[i] - states[j])
                require(0 < delta < endpoint, '0 < delta < endpoint')
                for e in factor:
                    delta = gap_step(delta, e)
                    require(delta is not None, 'delta is not None')
                require(
                    delta == abs(states[i + k] - states[j + k]),
                    'delta == abs(states[i+k]-states[j+k])',
                )
                bridge_checks += 1
    resets = []
    for h in (1, 3, 5, 9, 21, 41):
        d0 = (3 ** (h + 1) - 1) // 4
        word = driver(3, h + 1, F(3, 2))
        require(word[0] == 2 and d0 % 3 != 0, 'word[0] == 2 and d0 % 3 != 0')
        d = gap_step(d0, 2)
        require(d == 3**h, 'd == 3**h')
        for i, e in enumerate(word[1:], 1):
            require(d % 3 == 0, 'd % 3 == 0')
            d = gap_step(d, e)
            require(
                d == 2 ** sum(word[1 : i + 1]) * 3 ** (h - i),
                'd == 2**sum(word[1:i+1])*3**(h-i)',
            )
        resets.append(
            dict(h=h, input=d0, after_first_B=3**h, end=d, zero_correction_steps=h)
        )
    return dict(
        native_adjacent_pairs_checked=checked,
        nearest_examples=examples,
        autocorrelation_entries_checked=correlations_checked,
        single_path_window_bridge_checks=bridge_checks,
        valuation_resets=resets,
        five_nonunique_gap=five,
        standalone_first_test=dict(
            input_cap=2048,
            word_cap=120,
            largest_survival=best,
            maximizing_inputs=[r for r in records if r[0] == best],
        ),
        all_phase_first_test=dict(
            input_cap=2048,
            word_cap=120,
            phase_cells=121,
            largest_survival=global_best,
            maximizing_case_count=len(phase_best),
            examples=phase_best[:4],
        ),
        limitation='Gap survival exactly characterizes some translated native pair and its multiplicity. It provides no anchor at zero, no all-wide coverage, and no FAST implication.',
    )
