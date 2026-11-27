"""Exact finite controls for coupled source descent and conductor transport.

Uses integer and rational arithmetic. Full declared ranges run by default;
all-parameter statements are proved in L3880-L3882, not inferred here.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
FIXTURES = json.loads((Path(__file__).resolve().parent /
                       "assets/source_words.json").read_text())


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise RuntimeError(message)


def step(x, a=3, b=1):
    return (a * x + b) // 2 if x & 1 else x // 2


def iterate(x, count, a=3, b=1):
    for _ in range(count):
        x = step(x, a, b)
    return x


def v2(x):
    require(x > 0, "positive valuation input")
    return (x & -x).bit_length() - 1


def word(x, count):
    letters = []
    for _ in range(count):
        letters.append(x & 1)
        x = step(x)
    return letters, x


def row(letters):
    s = carry = 0
    for t, parity in enumerate(letters):
        if parity:
            s += 1
            carry *= 3
        else:
            carry += 1 << t
    return s, carry


def finite_positive_realizer(letters):
    s, carry = row(letters)
    modulus = 1 << len(letters)
    y = (-carry * pow(3, -s, modulus)) % modulus
    seed = (y - 1) % modulus
    if not seed:
        seed += modulus
    actual, endpoint = word(seed, len(letters))
    require(actual == letters, "finite realizer word")
    return seed, endpoint


def reverse_fiber(endpoint, count):
    values = {endpoint}
    sizes = [1]
    for _ in range(count):
        previous = {2 * value for value in values}
        previous.update((2 * value - 1) // 3 for value in values
                        if (2 * value - 1) % 3 == 0 and value >= 2)
        values = previous
        sizes.append(len(values))
    return values, sizes


def conductor(d):
    # The dyadic parity map on the rational -1/3^d. Each odd step
    # removes exactly one ternary denominator until an integer is reached.
    numerator, exponent, clock, letters = -1, d, 0, []
    while exponent:
        parity = numerator & 1
        letters.append(parity)
        if parity:
            numerator = (numerator + 3 ** (exponent - 1)) // 2
            exponent -= 1
        else:
            numerator //= 2
        clock += 1
    return clock, numerator, letters


def first_tests():
    two_even = one_even = prefix_guards = 0
    samples = []
    for seed in range(3, 20002, 2):
        d = v2(seed + 1)
        exit_state = iterate(seed, d)
        g = v2(exit_state)
        if g >= 2:
            expected = [0] + [1] * (d - 1) + [0, 1]
            actual, target = word(seed - 1, d + 2)
            require(actual == expected, "coupled two-even word")
            require(target == iterate(seed, d + 2), "coupled two-even merge")
            two_even += 1
        else:
            anchor = exit_state // 2
            e = v2(anchor + 1)
            if e >= 2:
                expected = [0] + [1] * (d - 1) + [0, 0, 1] + [0] * (e - 2)
                actual, target = word(seed - 1, d + 1 + e)
                bank = (anchor + 1) >> e
                require(actual == expected, "one-even companion word")
                require(target == bank, "one-even bank arrival")
                one_even += 1
                if len(samples) < 8:
                    samples.append({"seed": seed, "d": d, "e": e,
                                    "clock": d + 1 + e, "bank": bank,
                                    "original_endpoint": iterate(seed, d + 1 + e)})
        if seed < 501:
            # The exact first parity difference is the dyadic valuation
            # of the difference of two ORIGINAL integer sources.
            for other in range(1, seed):
                first = v2(seed - other)
                old, new = seed, other
                for _ in range(first):
                    require((old & 1) == (new & 1), "shared source cylinder")
                    old, new = step(old), step(new)
                require((old & 1) != (new & 1), "first source parity difference")
                require((1 << first) < seed, "original descent prefix bound")
                prefix_guards += 1

    # Complete fixed-clock inverse fibers test GLOBAL prefix changes,
    # not just a particular greedy path.
    fibers = []
    for d, e in ((2, 5), (3, 4), (4, 4), (5, 5), (6, 6),
                 (7, 7), (8, 8), (9, 9), (10, 10), (11, 11)):
        letters = [1] * d + [0] + [1] * e + [0]
        seed, endpoint = finite_positive_realizer(letters)
        values, sizes = reverse_fiber(endpoint, len(letters))
        require(seed in values, "original source in full inverse fiber")
        minimum = min(values)
        require(iterate(minimum, len(letters)) == endpoint, "inverse minimum witness")
        fibers.append({"d": d, "e": e, "clock": len(letters),
                       "seed": seed, "endpoint": endpoint,
                       "minimum_fixed_clock_source": minimum,
                       "fiber_size": sizes[-1], "max_layer_size": max(sizes),
                       "companion_bank": iterate(seed - 1, d + 1 + e)})

    # Exact theorem calibration: three smaller neighbors reach the same
    # bank, and every two-run source is fixed-clock minimal, including
    # nonminimal binary-cylinder lifts.
    neighbor_tests = 0
    for d in range(3, 11):
        for e in range(2, 11):
            letters = [1] * d + [0] + [1] * e + [0]
            first, _ = finite_positive_realizer(letters)
            for lift in (0, 1, 5):
                seed = first + (lift << len(letters))
                actual, endpoint = word(seed, len(letters))
                require(actual == letters, "lifted two-run input")
                bank = iterate(seed - 1, d + 1 + e)
                for decrement in (1, 2, 3):
                    alternate, alternate_bank = word(seed - decrement, d + 1 + e)
                    require(alternate_bank == bank, "three-neighbor common bank")
                    require(sum(alternate) == d, "three-neighbor odd budget")
                values, _ = reverse_fiber(endpoint, len(letters))
                require(min(values) == seed, "uniform two-run source minimality")
                neighbor_tests += 1

    # A changed clock genuinely escapes the fixed-clock restriction in
    # one case. For these small sources exhaust all smaller trajectories
    # through their first repeated state, so the result covers all clocks.
    asynchronous = []
    for fixture in FIXTURES["asynchronous_controls"]:
        seed, endpoint = fixture["source"], fixture["endpoint"]
        require(iterate(seed, fixture["clock"]) == endpoint,
                "original control endpoint and clock")
        hits = []
        checked_states = 0
        for smaller in range(1, seed):
            value, seen, clock = smaller, set(), 0
            while value not in seen:
                require(clock < 4096, "finite trajectory ceiling")
                if value == endpoint:
                    hits.append({"source": smaller, "clock": clock})
                seen.add(value)
                value = step(value)
                clock += 1
            require(value in (1, 2), "finite asynchronous control reaches cycle")
            checked_states += clock
        require(len(hits) == fixture["hits"], "exact smaller-source hit count")
        asynchronous.append({"source": seed, "endpoint": endpoint,
                             "smaller_source_hits": hits,
                             "checked_states": checked_states})

    # Evaluate the entire affine lift of genuine asynchronous collisions.
    # A finite collision need not have a contracting homogeneous slope.
    affine_lifts = []
    for fixture in FIXTURES["collisions"]:
        source, clock = fixture["source"], fixture["clock"]
        other, other_clock = fixture["other"], fixture["other_clock"]
        old_word, endpoint = word(source, clock)
        new_word, new_endpoint = word(other, other_clock)
        require(endpoint == new_endpoint == fixture["endpoint"],
                "asynchronous affine collision")
        old_s, old_c = row(old_word)
        new_s, new_c = row(new_word)
        scale = Fraction(2**other_clock * 3**old_s,
                         2**clock * 3**new_s)
        shift = Fraction(2**other_clock * old_c - 2**clock * new_c,
                         2**clock * 3**new_s)
        require(scale * (source + 1) + shift == other + 1,
                "full affine source relation")
        affine_lifts.append({"source": source, "old_clock": clock,
                             "other": other, "new_clock": other_clock,
                             "old_odd_count": old_s, "new_odd_count": new_s,
                             "old_word": "".join(map(str, old_word)),
                             "new_word": "".join(map(str, new_word)),
                             "old_y_carry": old_c, "new_y_carry": new_c,
                             "slope": [scale.numerator, scale.denominator],
                             "y_shift": [shift.numerator, shift.denominator],
                             "contracting_slope": scale < 1})
        for key in ("old_word", "new_word", "old_y_carry", "new_y_carry",
                    "slope", "y_shift"):
            if key in fixture:
                require(affine_lifts[-1][key] == fixture[key],
                        "retained complete collision row: " + key)
        if source == 159:
            require(source % 3 == 0 and 3**23 > 2**34,
                    "non-predecessor family and contracting slope")
        extra_odds = new_s - old_s
        require(extra_odds > 0, "positive extra-odd budget")
        for parameter in (0, 1, 2, 17):
            lifted_old = source + (1 << clock) * 3**extra_odds * parameter
            lifted_new = other + (1 << other_clock) * parameter
            old_parities, old_end = word(lifted_old, clock)
            new_parities, new_end = word(lifted_new, other_clock)
            require(old_parities == old_word and new_parities == new_word,
                    "full binary-cylinder collision lifts")
            require(old_end == new_end and lifted_new < lifted_old,
                    "infinite congruence-family descent calibration")

    # Seed 27 reaches 242 at clock eight, whereas its companion 26 is
    # already at 1. Exhaust every smaller source through its first repeat.
    lower_orbits = []
    for seed in range(1, 27):
        x, seen, maximum = seed, set(), seed
        while x not in seen:
            require(x != 242, "lower source unexpectedly reaches endpoint 242")
            seen.add(x)
            maximum = max(maximum, x)
            x = step(x)
        require(x in (1, 2), "lower-source trajectory cycle")
        lower_orbits.append({"seed": seed, "states_before_repeat": len(seen),
                             "maximum": maximum})
    require(iterate(27, 8) == 242 and iterate(26, 8) == 1,
            "whole-prefix seed 27 control")

    require(iterate(3, 3, 5, 1) == 2 and iterate(2, 3, 5, 1) == 8,
            "five-map adjacent-source countercontrol")
    require(iterate(9, 5, 3, -1) == iterate(10, 5, 3, -1) == 7,
            "minus-map identity increases source")
    require(iterate(5, 3, 3, -1) == 5 and iterate(1, 5, 5, 1) == 1,
            "signed and five-map cycles retained")

    # Once an inverse path has a genuine ternary denominator, neither
    # inverse letter can make its value integral.
    denominator_tests = 0
    for exponent in range(1, 7):
        for numerator in range(1, 200):
            if numerator % 3 == 0:
                continue
            x = Fraction(numerator, 3**exponent)
            for parity in (0, 1):
                new = (2 * x - 1) / 3 if parity else 2 * x
                expected = 3 ** (exponent + parity)
                require(new.denominator == expected, "persistent inverse denominator")
                denominator_tests += 1

    conductor_tests, conductor_samples = 0, []
    for d in range(1, 101):
        length, constant, parities = conductor(d)
        require(sum(parities) == d, "complete rational conductor odd count")
        require((constant == 0) == (d == 1), "positive conductor offset")
        if d >= 3 and d % 2:
            require(length > d + 2, "odd-depth conductor exceeds next ramp window")
        if d in (1, 2, 3, 4, 5, 7, 9, 11, 21, 51, 99):
            conductor_samples.append({"d": d, "length": length, "offset": constant,
                                      "ramp_precision": d + 2})
        if d <= 30:
            precision = length + 2
            modulus = 3**d
            next_bank = pow(2, -precision, modulus) if modulus > 1 else 1
            if next_bank % 2 == 0:
                next_bank += modulus
            bank = ((1 << precision) * next_bank - 1) // modulus
            require(bank > 0 and bank % 2, "positive two-run bank")
            actual, endpoint = word(bank, length)
            require(actual == parities, "full rational-conductor shadow")
            require(endpoint == constant + 4 * next_bank,
                    "retained conductor offset and exact next bank")
            conductor_tests += 1

    for d, length, offset in FIXTURES["conductor_samples"]:
        actual_length, actual_offset, _ = conductor(d)
        require((actual_length, actual_offset) == (length, offset),
                "retained rational-conductor witness")

    expected_counts = (5000, 2496, 62250, 216, 1596, 30)
    require((two_even, one_even, prefix_guards, neighbor_tests,
             denominator_tests, conductor_tests) == expected_counts,
            "declared finite domain coverage")
    return {"two_even_mergers": two_even, "one_even_bank_arrivals": one_even,
            "first_source_difference_tests": prefix_guards,
            "bank_samples": samples, "complete_inverse_fibers": fibers,
            "two_run_minimum_tests": neighbor_tests,
            "asynchronous_controls": asynchronous,
            "full_affine_collision_lifts": affine_lifts,
            "controls": {"five_adjacent_endpoints": [2, 8],
                         "minus_increasing_sources": [9, 10, 7],
                         "minus_cycle": [5, 3], "five_cycle": [1, 5]},
            "seed27_lower_orbits": lower_orbits,
            "persistent_denominator_tests": denominator_tests,
            "conductor_depths": 100, "conductor_shadow_tests": conductor_tests,
            "conductor_samples": conductor_samples}


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path,
                        default=Path(__file__).resolve().parent / 'output')
    args = parser.parse_args()
    result = {"standing": "Exact finite controls; no integer H1 source asserted",
              "tests": first_tests()}
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / 'checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result['tests'][key] for key in
                      ('two_even_mergers', 'one_even_bank_arrivals',
                       'first_source_difference_tests', 'two_run_minimum_tests',
                       'persistent_denominator_tests', 'conductor_depths',
                       'conductor_shadow_tests')}, sort_keys=True))
    print(result['standing'])
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
