"""Exact finite evidence for L825's local-charge obstruction.

Run from the repository root:
uv run --no-sync python \
wiki/theory/g1_tower/L825_pd_return_local_charge_obstruction/evidence/main.py

Default and --quick have the same small coverage, taking a few seconds:
four carry cycles with repetitions 1, 2, 5, 31; four finite-dual states;
the full terminating depth-4 witness; modular completions at depths 4..24;
all parity prefixes of lengths 0..8; and all admissible rungs of heights
2..10 with every seed residue. Integer arithmetic only, stdlib and tools.
Assets are resolved beside this script; no output is written.

The score bound certifies the infinite pd predicate for the small states.
The terminal witness is checked to its known trivial cycle, after which
scores decrease periodically. These finite checks neither test H1 itself
nor replace the proof for all depths, real coefficients, or repetitions.
"""

from __future__ import annotations

import json
from pathlib import Path

from tools import Checker, evidence_parser


def step(n: int) -> int:
    return (3 * n + 1) // 2 if n % 2 else n // 2


def depth(n: int) -> int:
    return ((n + 1) & -(n + 1)).bit_length() - 1


def features(n: int) -> tuple[int, int, int, int]:
    d = depth(n)
    return (*counts((n + 1) >> d), d)


def counts(m: int) -> tuple[int, int, int]:
    bits = bin(m)[2:]
    pairs = [bits[i:i + 2] for i in range(len(bits) - 1)]
    return pairs.count('00'), pairs.count('11'), 1 + pairs.count('01')


def maximum_score(n: int) -> tuple[int, int, int]:
    """Return score, least time and state with a certified infinite tail."""
    if n <= 0:
        raise ValueError('The selected return is defined here on positive integers')
    best_score, best_time, best_state = 3 * depth(n), 0, n
    k, state = 0, n
    left, right = 1, (n + 1) ** 3
    while left <= right:
        score = 3 * depth(state) - 2 * k
        if score > best_score:
            best_score, best_time, best_state = score, k, state
        state = step(state)
        k += 1
        left *= 32
        right *= 27
    return best_score, best_time, best_state


def selected_return(n: int) -> tuple[int, int]:
    _, time, state = maximum_score(step(n))
    return state, time + 1


def affine(word: str) -> tuple[int, int]:
    ones, carry = 0, 0
    for k, bit in enumerate(map(int, word)):
        carry = 3**bit * carry + bit * 2**k
        ones += bit
    return ones, carry


def cycle_trace(state: tuple[int, int, int], word: str):
    carry, previous_in, previous_out = state
    gain = [0, 0, 0]
    output = []
    for bit in map(int, word):
        out, carry = (3 * bit + carry) % 2, (3 * bit + carry) // 2
        for i, pair in enumerate(((0, 0), (1, 1), (0, 1))):
            gain[i] += int((previous_out, out) == pair)
            gain[i] -= int((previous_in, bit) == pair)
        output.append(str(out))
        previous_in, previous_out = bit, out
    return (carry, previous_in, previous_out), ''.join(output), tuple(gain)


def log_two_mod_three_power(target: int, exponent: int) -> tuple[int, int]:
    """Digit-lift a logarithm; never construct the enormous ordinary power."""
    if exponent < 1 or target % 3 == 0:
        raise ValueError('The target must be a unit modulo a positive power of 3')
    modulus, order = 3, 2
    value = 0 if target % 3 == 1 else 1
    for _ in range(1, exponent):
        modulus *= 3
        hits = [
            value + digit * order for digit in range(3)
            if pow(2, value + digit * order, modulus) == target % modulus
        ]
        if len(hits) != 1:
            raise ArithmeticError('The discrete-log digit lift was not unique')
        value = hits[0]
        order *= 3
    return value, order


def check_cycles(checks: Checker, rows: list[dict]) -> None:
    checks.check('four specified carry cycles are present', len(rows) == 4)
    for row in rows:
        state = tuple(row['state'])
        initial = (0, 0, 0)
        reached, _, _ = cycle_trace(initial, row['prefix'])
        checks.check('reachable cycle ' + row['input'], reached == state)
        end, output, gain = cycle_trace(state, row['input'])
        checks.check(
            'cycle trace ' + row['input'],
            end == state and output == row['output']
            and gain == tuple(row['gain']),
        )
        results = []
        for repetitions in (1, 2, 5, 31):
            word = row['prefix'] + row['input'] * repetitions
            m = int(word[::-1], 2)
            delta = tuple(y - x for x, y in zip(counts(m), counts(3 * m)))
            predicted = tuple(
                c + repetitions * g for c, g in zip(row['boundary'], row['gain'])
            )
            results.append(delta == predicted and m % 2 == 1)
        checks.check('pumped full-word counts ' + row['input'], all(results))


def check_small_returns(checks: Checker, rows: list[dict]) -> None:
    checks.check('four specified finite-dual transitions are present', len(rows) == 4)
    weighted = [0] * 4
    total = 0
    for row in rows:
        n = row['n']
        y, time = selected_return(n)
        delta = [v - u for u, v in zip(features(n), features(y))]
        checks.check(
            'certified pd transition from ' + str(n),
            maximum_score(n)[0] == 3 * depth(n)
            and maximum_score(y)[0] == 3 * depth(y)
            and (y, time) == (row['return'], row['time'])
            and delta == row['delta'],
        )
        weight = row['weight']
        checks.check('positive dual weight at ' + str(n), weight > 0)
        weighted = [x + weight * y for x, y in zip(weighted, delta)]
        total += weight
    checks.check('exact finite dual sum', weighted == [33, 0, 0, 0] and total == 44)
    checks.check('trivial-cycle return boundary', selected_return(1) == (1, 2))
    checks.check('even entry return boundary', selected_return(2) == (1, 1))
    checks.check(
        'depth alone fails despite a threshold of four',
        rows[-1]['delta'][-1] == 5 and depth(rows[-1]['n']) == 7,
    )


def check_prefixes(checks: Checker) -> None:
    okay = True
    count = 0
    for length in range(9):
        modulus = 2**length
        for value in range(modulus):
            word = ''.join(str((value >> k) & 1) for k in range(length))
            ones, carry = affine(word)
            seed = (-carry * pow(3**ones, -1, modulus)) % modulus
            # A positive representative, including the all-zero prefix.
            n = seed + modulus
            state = n
            for bit in map(int, word):
                okay = okay and state % 2 == bit
                state = step(state)
            okay = okay and modulus * state == 3**ones * n + carry
            if ones:
                okay = okay and carry % 3 != 0
            count += 1
    checks.check('all prefix branch guards and affine carries through length 8',
                 okay and count == 511)


def check_keyholes(checks: Checker) -> None:
    okay = True
    signs = set()
    rungs = 0
    residues = 0
    for a in range(2, 11):
        modulus = 2**a
        k = 1
        while 3**k < 2 * modulus:
            delta = modulus - 3**k
            conductor = abs(delta)
            if 1 < conductor < modulus:
                signs.add(1 if delta > 0 else -1)
                q = modulus // conductor
                readings = [
                    ((conductor * seed) % modulus) % conductor
                    for seed in range(modulus)
                ]
                okay = okay and readings[0] == readings[1] == 0
                okay = okay and all(
                    (reading == 0) == (seed <= q)
                    for seed, reading in enumerate(readings)
                )
                rungs += 1
                residues += modulus
            k += 1
    checks.check('both conductor signs and the {0,1} collision', signs == {-1, 1})
    checks.check('zero keyhole bit iff canonical seed <= Q', okay)
    print('  keyhole finite coverage:', rungs, 'rungs,', residues, 'residues')


def check_terminal(checks: Checker, row: dict) -> None:
    d, b, length, ones = (row[key] for key in ('d', 'b', 'L', 'O'))
    word = '1' * d + '0' + '1' * b
    observed_ones, carry = affine(word)
    checks.check(
        'terminal carry from the literal +1 recursion',
        observed_ones == ones and length == len(word) and carry == row['carry']
        and carry == 3**(d + b) + 2**d * 3**b - 2**(d + b + 1),
    )
    h = row['terminal_exponent']
    numerator, denominator = 2**(length + h) - carry, 3**ones
    n, remainder = divmod(numerator, denominator)
    checks.check('terminal seed integrality and positivity', remainder == 0 and n > 0)
    if remainder or n <= 0:
        return
    states = []
    state = n
    actual = []
    for _ in range(length + h + 4):
        states.append(state)
        actual.append(str(state % 2))
        state = step(state)
    checks.check('complete terminal parity word',
                 ''.join(actual) == word + '0' * h + '1010')
    checks.check('exact terminal power and trivial tail',
                 states[length] == 2**h and states[length + h:] == [1, 2, 1, 2])
    scores = [3 * depth(x) - 2 * k for k, x in enumerate(states)]
    # Once the [1,2] tail is reached, each later two-step shift lowers score by 4.
    argmax_after_zero = max(range(1, len(scores)), key=lambda k: scores[k])
    y = states[d + 1]
    checks.check('terminal witness is pd using its complete tail',
                 scores[0] == max(scores) == 3 * d)
    checks.check(
        'exact selected return and its depth',
        argmax_after_zero == d + 1 == row['return_time']
        and depth(y) == b and b > d,
    )
    checks.check(
        'positive carry yields length growth',
        y * 2**(d + 1) == 3**d * n + 3**d - 2**d
        and y > 2 * n
        and n.bit_length() == row['seed_bits']
        and y.bit_length() == row['return_bits'],
    )
    checks.check('terminal binary features',
                 list(features(n)) == row['features_before']
                 and list(features(y)) == row['features_after'])
    checks.check(
        'dropping or reversing the carry loses this seed congruence',
        pow(2, length + h, denominator) != 0
        and (pow(2, length + h, denominator) + carry) % denominator != 0,
    )
    period = 2 * 3**(ones - 1)
    lengths = []
    repeats_okay = True
    for repeat in (0, 1, 2):
        exponent = h + repeat * period
        lifted, rem = divmod(2**(length + exponent) - carry, denominator)
        state = lifted
        bits = []
        for _ in range(length):
            bits.append(str(state % 2))
            state = step(state)
        lengths.append((lifted + 1).bit_length())
        repeats_okay = repeats_okay and rem == 0 and ''.join(bits) == word
        repeats_okay = repeats_okay and state == 2**exponent and depth(lifted) == d
    checks.check('same pd prefix at larger terminal exponents',
                 repeats_okay and lengths[0] < lengths[1] < lengths[2])


def check_modular_family(checks: Checker) -> None:
    okay = True
    count = 0
    for d in range(4, 25):
        b = (5 * d + 2) // 3
        word = '1' * d + '0' + '1' * b
        ones, carry = affine(word)
        value, period = log_two_mod_three_power(carry, ones)
        h = (value - len(word)) % period
        if h == 0:
            h += period
        while len(word) + h <= carry.bit_length():
            h += period
        modulus = 3**ones
        okay = okay and pow(2, len(word) + h, modulus) == carry % modulus
        okay = okay and pow(2, period, modulus) == 1
        okay = okay and pow(2, period // 3, modulus) != 1
        okay = okay and b > d and 5 * d <= 3 * b <= 5 * d + 2
        okay = okay and 3 * b - 2 * d > 3 * (d - 1)
        count += 1
    checks.check('modular completion and peak controls for depths 4 through 24',
                 okay and count == 21)


def main() -> int:
    evidence_parser(__doc__).parse_args()
    data = json.loads((Path(__file__).parent / 'assets' / 'witnesses.json').read_text())
    checks = Checker()
    check_cycles(checks, data['cycles'])
    check_small_returns(checks, data['finite_dual'])
    check_prefixes(checks)
    check_keyholes(checks)
    check_terminal(checks, data['terminal'])
    check_modular_family(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
