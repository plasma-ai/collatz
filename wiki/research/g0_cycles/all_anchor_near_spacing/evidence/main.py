"""Replay the all-anchor near-cell counterwords and their finite census.

Run from the repository root:
uv run --no-sync python wiki/research/g0_cycles/all_anchor_near_spacing/evidence/main.py

Default: exact rational reconstruction, primitive integer coefficients, all
original and all anchored transformed pairs, powers 1 through K-1, gauge
identities, signed/multiplier controls, and the complete near-cell census for
A<=27. Expected runtime: a few minutes. --quick omits only the census; it
retains both counterwords and every stated finite-power test. Python integers
and Fraction are exact. No discovery code, cached output, or private file is
consumed. All mathematical guards remain active with python -O. This checks
finite counterexamples to a spacing supplier, not the integer-cycle conjecture.
"""

from fractions import Fraction
import json
from math import gcd
from pathlib import Path
import time

from tools import Checker, evidence_parser
from util import census, replay


HERE = Path(__file__).resolve().parent


def witness_checks(data):
    summaries = {}
    for name in ('W27', 'W65star'):
        result = replay.replay(data[name])
        powers = result['powers']
        replay.require(all(row['zero_pairs'] == 0 for row in powers.values()),
                       'displayed witnesses have no equal transformed entries')
        replay.require(powers[1]['min_matched'] == data[name]['j1']['min_matched_pairs_per_anchor'],
                       'matched source-context coverage')
        replay.require(list(powers[1]['best'][1:4]) == data[name]['j1']['at'][:3],
                       'displayed worst anchor and pair')
        failures = [j for j, row in powers.items() if row['failing_anchors']]
        if name == 'W27':
            replay.require(failures == [2, 4, 10], 'small witness finite-power limitation')
            replay.require(min(row['best'][0] for row in powers.values()) == Fraction(2564144, 5077565),
                           'small witness stronger-test failure')
        else:
            replay.require(not failures, 'every power 1 through 40 passes every anchor')
            replay.require(min(row['best'][0] for row in powers.values()) == Fraction(data[name]['j1']['min']),
                           'finite-power family minimum occurs at power one')
        summaries[name] = dict(original=str(result['original']['best'][0]),
                               all_anchor=str(powers[1]['best'][0]),
                               powers=len(powers), pairs=sum(row['tested'] for row in powers.values()))
    print(json.dumps(summaries, sort_keys=True))


def fixed_anchor_control(data):
    row = data['L1106']
    word = list(map(int, row['word']))
    _, d, nums = replay.orbit(word)
    replay.require(d == row['D'], 'L1106 reduced denominator')
    old = replay.original(word, nums, d)
    replay.require(old['best'][0] == Fraction(row['original_minimum']), 'L1106 original spacing')
    minima = []
    for anchor, bit in enumerate(word):
        if bit:
            transformed = replay.transform(word, nums, d, anchor)
            check = replay.transformed(transformed, d)
            minima.append(check['best'][0])
    replay.require(len(minima) == 41 and sum(v >= 1 for v in minima) == row['anchors_passing'],
                   'L1106 is a fixed-anchor control, not an all-anchor survivor')
    replay.require(min(minima) == Fraction(row['anchor_minimum']), 'L1106 all-anchor minimum')


def gauge_samples():
    cells = [(10,6), (16,10), (24,15), (30,18), (27,17), (46,29), (65,41), (11,7)]
    total = expected = 0
    scales = set()
    for a, k in cells:
        word = [1] * k + [0] * (a - k)
        _, d, nums = replay.orbit(word)
        _, _, h0, _ = replay.parameters(word)
        g = gcd(a, k)
        for h in [h0 + t * (k // g) for t in range(g)]:
            for power in sorted({1, 2, 3, k - 1}):
                if power * h % k == 0:
                    continue
                expected += k
                base = replay.transform(word, nums, d, 0, power, h=h)
                for m in range(k):
                    rotated = replay.transform(word, nums, d, m, power, h=h)
                    scales.add(replay.gauge_check(base, rotated, a, k, m))
                    total += 1
    replay.require(total == expected and scales == {'1', '1/2'},
                   'all stated gauge samples and both primitive scales')
    print(f'Gauge samples: {total} anchored systems.')


def integer_controls():
    rows = replay.controls()
    replay.require(len(rows) == 9, 'all signed and multiplier controls')
    replay.require(sum(r['zero_pairs'] for r in rows) == 35,
                   'zero differences are omitted, including 5x+1 through 1')
    print(f"Integer controls: {len(rows)} cycles; {sum(r['transformed_pairs'] for r in rows)} nonzero transformed pairs.")


def finite_census():
    expected = json.loads((HERE / 'assets' / 'finite_cells.json').read_text())
    cells = []
    for a in range(3, 28):
        for k in range(2, a):
            g = gcd(a, k)
            if k // g < 2 or 2 ** a <= 3 ** k:
                continue
            h = pow(a // g, -1, k // g)
            u = (a * h - g) // k
            if 3 ** h > 2 ** u:
                cells.append((a, k))
    replay.require(cells == [(row['A'], row['K']) for row in expected],
                   'all canonically near cells with A<=27')
    for row in expected:
        actual = census.run(row['A'], row['K'])
        replay.require(actual == row, f"complete finite census at {(row['A'], row['K'])}")
    print(f"Census: {len(cells)} near cells; {sum(row['total'] for row in expected)} primitive necklaces.")


def main():
    args = evidence_parser(__doc__).parse_args()
    checks = Checker()
    data = json.loads((HERE / 'assets' / 'witnesses.json').read_text())
    legs = [('counterwords and powers 1 through K-1', lambda: witness_checks(data)),
            ('L1106 all-anchor negative control', lambda: fixed_anchor_control(data)),
            ('primitive anchor gauge identity samples', gauge_samples),
            ('signed and multiplier integer controls', integer_controls)]
    if not args.quick:
        legs.append(('complete near-cell census for A<=27', finite_census))
    else:
        print('Quick mode: finite minimality and uniqueness census omitted.')
    for name, operation in legs:
        began = time.monotonic()
        try:
            operation()
        except Exception as error:
            checks.check(name, False, str(error))
        else:
            checks.check(name, True)
        print(f'{name}: {time.monotonic() - began:.2f} seconds')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
