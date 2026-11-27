"""Exact certificates for lattice, profile, and lifted-window reserve limits.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/evidence/main.py
Both modes perform the full check. Use --part to replay one named component.
Expected runtime is a few minutes. Integer and rational arithmetic recomputes
literal source/quotient data, all certificate columns, native guards, finite
candidate failures, and four control cycles. SymPy computes exact determinants;
no optimizer is called. The mathematical proofs state each finite-to-universal
implication. These checks neither establish Collatz nor independently review
the proofs, and do not numerically certify the count-limit argument.
"""

from __future__ import annotations

import json
from fractions import Fraction
from functools import cache, lru_cache, reduce
from itertools import product
from math import gcd
from pathlib import Path

import sympy as sp
from util.profiles import (
    CONTROL_CYCLES,
    ROOT,
    accumulate,
    at,
    check_transport,
    closed_states,
    energy,
    energy_features,
    histogram,
    lattice,
    local,
    model,
    moments,
    observations,
    odd_exit,
    peak,
    peak_features,
    profile,
    replay,
    require,
    step,
    unsigned,
)

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'


@cache
def load(name: str) -> dict:
    """Read an exact input from its retained mathematical home."""
    return json.loads((ASSETS / name).read_text())


def tuple_tree(value: object) -> object:
    """Normalize JSON arrays for comparison with actual tuple observations."""
    return tuple(map(tuple_tree, value)) if isinstance(value, list) else value


def lattice_check() -> dict:
    """Replay the complete finite-vector return and fine threshold fixtures."""
    record = load('lattice_return.json')
    item = record['witness']
    n, m = (int(item[key], 16) for key in ('source_hex', 'target_hex'))
    replay(n, m, record['parities'])
    require(
        len(record['parities']) == 1054 and sum(record['parities']) == 665,
        'declared lattice path',
    )
    require(
        local(n) == local(m) == tuple_tree(item['data']),
        'lattice complete boundary return',
    )
    require(
        lattice(n, 256) == lattice(m, 256) == tuple(item['common_R']),
        'all 256 lattice coordinates return',
    )
    require(n.bit_length() == m.bit_length() == 1119, 'lattice source size')
    # The compact-support statistic is not fixed leading-digit information.
    for a, b in ((21, 17), (41, 35)):
        center = 2**a * 3**b
        low, high = center - 1, center + 1
        require(low % 3 and high % 3, 'threshold endpoints are units')
        require(bin(low)[2:10] == bin(high)[2:10], 'eight leading binary digits agree')
        require(
            model.ternary(low)[:8] == model.ternary(high)[:8],
            'eight leading ternary digits agree',
        )
        require(
            low.bit_length() == high.bit_length()
            and len(model.ternary(low)) == len(model.ternary(high)),
            'threshold heights agree',
        )
        require(lattice(high, 4)[3] == lattice(low, 4)[3] + 1, 'R4 threshold jump')
    return {'returned_lattice_coordinates': 256, 'native_steps': 1054}


def gram_check() -> dict:
    """Recompute two positive definite Gram increases from literal integers."""
    record = load('gram_return.json')
    item = record['witness']
    n, m = (int(item[key], 16) for key in ('source_hex', 'target_hex'))
    replay(n, m, record['parities'])
    require(
        len(record['parities']) == 1054 and sum(record['parities']) == 665,
        'declared Gram path',
    )
    require(
        local(n) == local(m) == tuple_tree(item['local_data']),
        'Gram complete boundary return',
    )
    require(local(n)[0] == (94, 1119, 0, 1, 0), 'Gram boundary fixture')
    source, target = profile(n), profile(m)
    require(
        list(source) == item['source_profile']
        and list(target) == item['target_profile'],
        'recomputed signed profiles',
    )
    require(unsigned(n) == unsigned(m), 'entire unsigned profile agrees')
    leading = []
    for power in (0, 1):
        matrix = sp.zeros(12)
        for sign, values in ((1, target), (-1, source)):
            for h in range(2, len(values)):
                row = [at(values, h + j) for j in range(12)]
                for i in range(12):
                    for j in range(12):
                        matrix[i, j] += sign * h**power * row[i] * row[j]
        require(
            [[-int(matrix[i, j]) for j in range(12)] for i in range(12)]
            == item['differences'][power],
            'recomputed integer Gram difference',
        )
        minors = [int(matrix[:j, :j].det()) for j in range(1, 13)]
        require(all(value > 0 for value in minors), 'Sylvester positive definiteness')
        leading.append(minors[:3])
    require(
        leading
        == [
            [85916, 6771864192, 516559117103104],
            [31680124, 920615967234556, 24768355427411209918608],
        ],
        'leading minor fixtures',
    )
    require(energy(n, (1,), 0) - energy(m, (1,), 0) == -85916, 'simple energy drop')
    c = unsigned(n)
    drop = sum(
        (c[h] ** 2 - source[h] ** 2 - c[h] ** 2 + target[h] ** 2) // 4
        for h in range(2, len(c))
    )
    require(drop == 21479, 'complement escapes Gram obstruction')
    return {
        'positive_definite_width': 12,
        'height_powers': [0, 1],
        'complement_drop': drop,
    }


def cones_check() -> dict:
    """Recompute every column of three exact positive edge balances."""
    sizes = []
    for filename, expected, complementary in (
        ('energy_six.json', 144, False),
        ('energy_eleven.json', 235, False),
        ('complement_seventeen.json', 286, True),
    ):
        record = load(filename)
        total = {}
        weight_sum = Fraction(0)
        escape = Fraction(0)
        require(len(record['certificate']) == expected, 'declared cone support')
        for n, weight in record['certificate']:
            weight = Fraction(weight)
            require(weight > 0 and n > 1 and n % 3, 'positive literal edge weight')
            m = step(n)
            weight_sum += weight
            accumulate(
                total,
                weight,
                energy_features(n, record['filters'], complementary),
                energy_features(m, record['filters'], complementary),
            )
            if not complementary:
                escape += weight * sum(
                    sign * energy(x, (0, 2, -1), 0)
                    for x, sign in ((n, 1), (m, -1))
                    if observations(x)[0][0] == 17
                )
        require(
            weight_sum == 1 and all(value <= 0 for value in total.values()),
            'nonpositive exact cone balance',
        )
        require(
            all(value == 0 for key, value in total.items() if key[0] == 'f'),
            'every local indicator cancels',
        )
        require(
            sum(value < 0 for value in total.values()) == record['negative_columns'],
            'strict negative column count',
        )
        if not complementary:
            require(
                escape > 0, 'full PSD direction escapes the finite cone certificate'
            )
        sizes.append(expected)
    return {'exact_cone_supports': sizes}


def sources() -> list[int]:
    """Form the exact finite regression set, including the full retained packet."""
    base = ROOT / 'wiki/theory/models_computation'
    packet = json.loads(
        (
            base / 'L9884_joint_halving_reserve/evidence/assets/packet_sources.json'
        ).read_text()
    )
    circulation = json.loads(
        (
            base / 'L9883_local_feature_circulation/evidence/assets/circulation.json'
        ).read_text()
    )
    require(len(packet) == 191, 'all retained packet edges included')
    return sorted(
        set(packet) | {n for n, _ in circulation} | {n for n in range(2, 1000) if n % 3}
    )


def transport_check() -> dict:
    """Test the stated literal transport and odd-exit fixtures."""
    inputs = sources()
    require(len(inputs) == 1254, 'declared finite source set')
    odd = 0
    for n in inputs:
        for width in (1, 2):
            check_transport(n, width)
        e, clock = odd_exit(n)
        x = n
        for _ in range(clock):
            require(x > 1 and x % 2 == 1, 'actual odd-run guard')
            x = step(x)
        require(x == e and (e == 1 or e % 2 == 0), 'literal odd exit')
        if n % 2:
            successor, remaining = odd_exit(step(n))
            require(
                (successor, remaining) == (e, clock - 1), 'all tested odd-edge payments'
            )
            odd += 1
        # Signed/unsigned profiles are exactly the width-one populations.
        rows = histogram(n, 1)
        require(
            all(
                profile(n)[h] == rows[h][0] - rows[h][1]
                and unsigned(n)[h] == sum(rows[h])
                for h in range(1, len(rows))
            ),
            'profile population identities',
        )
    require(odd == 674, 'odd/even partition')
    return {
        'literal_transport_sources': len(inputs),
        'odd_edges': odd,
        'even_edges': len(inputs) - odd,
    }


def path_check(item: dict, record: dict) -> tuple[int, int, int, int]:
    """Check a composed native path and all matched exit data."""
    n, m = (int(item[key], 16) for key in ('source_hex', 'target_hex'))
    word = record['blocks'][item['block_index']]
    replay(n, m, word, record['follow_parities'])
    en, kn = odd_exit(n)
    em, km = odd_exit(m)
    require(kn == km and local(en) == local(em), 'matched literal exit data and clock')
    require(
        en == int(item['exit_source_hex'], 16)
        and em == int(item['exit_target_hex'], 16),
        'recomputed exit integers',
    )
    require(tuple_tree(item['local_data']) == local(en), 'declared exit observations')
    return n, m, en, em


def moment_check() -> dict:
    """Replay the positive 21-path signed moment balance."""
    record = load('shuffled_paths.json')
    require(len(record['certificate']) == 21, '21-path moment support')
    total = {}
    weight_sum = Fraction(0)
    escape = Fraction(0)
    q_values = set()
    for item in record['certificate']:
        weight = Fraction(item['weight'])
        require(weight > 0, 'positive moment path weight')
        weight_sum += weight
        _, _, en, em = path_check(item, record)
        q_values.add(observations(en)[0][0])
        a, b = moments(en), moments(em)
        accumulate(total, weight, a, b)
        for key, difference in item['moment_differences']:
            _, _, width, s, t, power = key
            raw_key = ('pair', width, s, t, power)
            require(a[raw_key] - b[raw_key] == difference, 'literal moment difference')
        escape += weight * (peak(en, (0, 0, 0, 1), 0) - peak(em, (0, 0, 0, 1), 0))
    require(
        weight_sum == 1 and not any(total.values()),
        'every signed moment and local feature balances',
    )
    require(q_values == {33} and escape > 0, 'nonadditive peak escapes moment balance')
    return {'moment_paths': 21, 'raw_moments': 26, 'peak_escape_positive': True}


def peak_check() -> dict:
    """Replay the complete 65-filter obstruction and its strict escapes."""
    record = load('peak_cone.json')
    require(
        load('peak_escapes.json')
        == {
            'moment_filter': [0, 0, 0, 1],
            'common_filter': [0, 3, 1, 0],
            'q': 33,
            'power': 0,
        },
        'declared escaping directions',
    )
    expected = [list(v) for v in product(range(3), repeat=4) if reduce(gcd, v) == 1]
    require(
        record['filters'] == expected and len(expected) == 65,
        'complete primitive box-two filter set',
    )
    require(len(record['certificate']) == 53, '53-path peak support')
    total = {}
    weight_sum = clock_sum = escape = Fraction(0)
    for item in record['certificate']:
        weight = Fraction(item['weight'])
        require(weight > 0 and item['path'][0] == 'path', 'positive native peak path')
        weight_sum += weight
        _, filename, index, _ = item['path']
        paths = load(filename)
        row = dict(item, block_index=index)
        # This certificate retains the endpoints; the full source record gives
        # the local-data field checked separately below.
        n, m = (int(item[key], 16) for key in ('source_hex', 'target_hex'))
        replay(n, m, paths['blocks'][index], paths['follow_parities'])
        en, kn = odd_exit(n)
        em, km = odd_exit(m)
        require(
            en == int(row['exit_source_hex'], 16)
            and em == int(row['exit_target_hex'], 16),
            'peak exit arithmetic',
        )
        require(kn == km and local(en) == local(em), 'peak matched exit data')
        accumulate(
            total,
            weight,
            peak_features(en, record['filters']),
            peak_features(em, record['filters']),
        )
        clock_sum += weight * (kn - km)
        for x, sign in ((en, 1), (em, -1)):
            if observations(x)[0][0] == 33:
                escape += sign * weight * peak(x, (0, 3, 1, 0), 0)
    require(weight_sum == 1 and clock_sum == 0, 'peak weights and clock')
    require(
        all(value <= 0 for value in total.values()),
        'all peak and moment columns nonpositive',
    )
    require(
        all(value == 0 for key, value in total.items() if key[0] == 'f'),
        'peak local cancellation',
    )
    require(
        sum(value < 0 for value in total.values())
        == record['strict_negative_columns']
        == 188,
        'peak negative columns',
    )
    old_gain = Fraction(0)
    old = load('shuffled_paths.json')
    for item in old['certificate']:
        _, _, en, em = path_check(item, old)
        old_gain += Fraction(item['weight']) * (
            peak(en, (0, 3, 1, 0), 0) - peak(em, (0, 3, 1, 0), 0)
        )
    require(escape > 0 and old_gain > 0, 'same wider filter escapes both certificates')
    return {
        'peak_paths': 53,
        'filters': 65,
        'escaping_filter': [0, 3, 1, 0],
        'both_gains_positive': True,
    }


def candidates_check() -> dict:
    """Re-evaluate both finite lifts and their actual unpaid edges."""
    stats = []
    for filename, size, failure in [
        ('window_candidate.json', 341, 1006),
        ('window_candidate_native.json', 423, 1000),
    ]:
        record = load(filename)
        coefficients = [
            (tuple(key), Fraction(weight)) for key, weight in record['coefficients']
        ]
        require(
            len(coefficients) == size
            and all(weight >= 0 for _, weight in coefficients),
            'finite nonnegative coefficient list',
        )
        require(record['sources'] == sources(), 'complete common finite source packet')

        def value(n: int, coefficients: list = coefficients) -> Fraction:
            exit_value, clock = odd_exit(n)
            data = moments(exit_value)
            return clock + sum(
                (weight * data.get(key, 0) for key, weight in coefficients), Fraction(0)
            )

        require(
            all(value(n) > value(step(n)) for n in record['sources']),
            'exact finite candidate payments',
        )
        require(
            value(failure) <= value(step(failure)), 'displayed candidate counterexample'
        )
        failures = 0
        for item in record['native_blocks']:
            n, m = (int(item[key], 16) for key in ('source_hex', 'target_hex'))
            replay(n, m, record['word'])
            drop = value(n) - value(m)
            require(drop == Fraction(item['drop']), 'held-out exact candidate drop')
            failures += drop <= 0
        require(failures == (7 if size == 341 else 8), 'held-out failure count')
        if size == 423:
            paths = load('balanced_paths.json')
            require(len(paths['all_test_rows']) == 51, '51 fitted native paths')
            for item in paths['all_test_rows']:
                n, m, _, _ = path_check(item, paths)
                require(
                    value(n) - value(m) > len(paths['blocks'][item['block_index']]),
                    'exact fitted terminal path payment',
                )
            item = paths['all_test_rows'][0]
            n = int(item['source_hex'], 16)
            n = step(n)
            require(
                n % 2 == 0 and odd_exit(step(n))[1] == 2,
                'first fitted path interior fixture',
            )
            require(
                value(n) < value(step(n)),
                'fitted terminal path has an unpaid interior edge',
            )
        stats.append(
            {'terms': size, 'small_failure': failure, 'held_out_failures': failures}
        )
    return {'finite_candidates': stats}


def signed_check() -> dict:
    """A signed finite fit is retained only with its missing lower bound."""
    record = load('signed_quadratic_candidate.json')
    coefficients = [
        (tuple(key), Fraction(weight)) for key, weight in record['coefficients']
    ]

    @lru_cache(maxsize=4000)
    def data(n: int) -> dict:
        if n == 1:
            return {}
        p, c = profile(n), unsigned(n)
        f = observations(n)[0]
        populations = (
            [(a + b) // 2 for a, b in zip(c, p)],
            [(a - b) // 2 for a, b in zip(c, p)],
        )
        result = {('f', *f): 1}
        for power in (0, 1):
            for i in range(6):
                for j in range(i, 6):
                    result['Q', f[0], power, i, j] = sum(
                        h**power
                        * at(populations[i // 3], h + i % 3)
                        * at(populations[j // 3], h + j % 3)
                        for h in range(2, n.bit_length() + 1)
                    )
        return result

    def value(n: int) -> Fraction:
        features = data(n)
        return sum(
            (weight * features.get(key, 0) for key, weight in coefficients), Fraction(0)
        )

    require(
        coefficients and any(weight < 0 for _, weight in coefficients),
        'signed coefficients are explicit',
    )
    require(
        all(value(n) > value(step(n)) for n in sources()),
        'signed fit pays the stated finite source set',
    )
    return {
        'signed_quadratic_terms': len(coefficients),
        'finite_sources': len(sources()),
        'global_lower_bound': 'unproved',
    }


def controls_check() -> dict:
    """Enforce four literal cycle obstructions for the total lifted readout."""
    for multiplier, offset, cycle in CONTROL_CYCLES:
        require(
            all(n > 1 and n % multiplier for n in cycle), 'control halt/unit guards'
        )
        require(
            all(
                step(n, multiplier, offset) == cycle[(i + 1) % len(cycle)]
                for i, n in enumerate(cycle)
            ),
            'exact control cycle',
        )
        values = []
        for n in cycle:
            e, clock = odd_exit(n)
            values.append(
                clock + (observations(e)[0][0] == 33) * peak(e, (0, 3, 1, 0), 0)
            )
        drops = [v - values[(i + 1) % len(values)] for i, v in enumerate(values)]
        require(
            sum(drops) == 0 and min(drops) <= 0,
            'total peak readout obstructed on control cycle',
        )
    return {'control_cycles': 4}


def diagnostics_check() -> dict:
    """Check machine structure, division populations and scoped parity fixtures."""
    table = model.transition_table()
    states = set(range(len(table)))
    for _ in range(6):
        states = {table[q][2] for q in states}
    require(states == {41}, 'six-2 reset of the retained complete machine')
    recurrent = closed_states()
    require(
        len(recurrent) == 20891 and len(table) - len(recurrent) == 25,
        'recurrent and transient state counts',
    )
    reverse = {q: [] for q in recurrent}
    for q in recurrent:
        for target in table[q]:
            reverse[target].append(q)
    reached = {41}
    queue = [41]
    for q in queue:
        for predecessor in reverse[q]:
            if predecessor not in reached:
                reached.add(predecessor)
                queue.append(predecessor)
    require(
        reached == set(recurrent) and table[41][2] == 41,
        'closed class strongly connected and aperiodic',
    )
    transient = set(range(len(table))) - set(recurrent)
    remaining = set(transient)
    while remaining:
        sinks = {
            q for q in remaining if not any(target in remaining for target in table[q])
        }
        if not sinks:
            break
        remaining -= sinks
    require(bool(remaining), 'transient subgraph really has a cycle')
    # Exact stationary one-digit covariance; no Gaussian assertion is tested.
    for b in (1, 2, 3, 5, 8):
        modulus = 2**b
        covariance = sum(
            (x - 1) * ((3 * carry + x) // modulus - 1)
            for carry in range(modulus)
            for x in range(3)
        )
        require(
            Fraction(covariance, 3 * modulus) == Fraction(2, 3 * modulus),
            'digit-sum covariance is nonzero at fixed halving',
        )
        for width in (1, 2, 3):
            size = 3**width
            for word in range(size):
                counts = [0] * size
                for carry in range(modulus):
                    counts[(size * carry + word) // modulus] += 1
                require(
                    all(
                        count in (modulus // size, (modulus + size - 1) // size)
                        for count in counts
                    ),
                    'exact conditional window population',
                )
    for exponent in (10, 20, 40):
        n = 5 * 2**exponent - 1
        m = step(n)
        require(
            n % 3 and n.bit_length() == m.bit_length() == exponent + 3,
            'short parity return height',
        )
        for _ in range(exponent - 1):
            require(
                n > 1 and m > 1 and n % 2 == m % 2 == 1,
                'short parity common odd prefix',
            )
            n, m = step(n), step(m)
    return {'division_exponents': [1, 2, 3, 5, 8], 'window_lengths': [1, 2, 3]}


def main() -> int:
    """Run all selected exact checks and propagate every failure."""
    parts = {
        'lattice': lattice_check,
        'gram': gram_check,
        'cones': cones_check,
        'transport': transport_check,
        'moments': moment_check,
        'peaks': peak_check,
        'candidates': candidates_check,
        'signed': signed_check,
        'controls': controls_check,
        'diagnostics': diagnostics_check,
    }
    parser = evidence_parser(__doc__)
    parser.add_argument('--part', choices=list(parts))
    args = parser.parse_args()
    checker = Checker()
    for name, function in parts.items():
        if args.part is not None and args.part != name:
            continue
        try:
            print(json.dumps(function(), sort_keys=True), flush=True)
            checker.check(name, True)
        except (ArithmeticError, ValueError, KeyError, IndexError) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
