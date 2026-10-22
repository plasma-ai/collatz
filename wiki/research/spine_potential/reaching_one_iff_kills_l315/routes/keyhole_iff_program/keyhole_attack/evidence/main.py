"""Exact finite evidence for the G1-K prefix-merger construction.

From the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/routes/\
keyhole_iff_program/keyhole_attack/evidence/main.py

Twenty finite carry fibres, 882 guarded CRT mergers, and full terminal
witnesses. Default and --quick agree; expected time is a few seconds.
Inputs: adjacent assets/prefix_mergers.json. Dependencies: stdlib and tools.
No files written. The finite checks do not test the infinite H1 predicate.
"""

from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path

from tools import Checker, evidence_parser


def step(n: int) -> int:
    return (3 * n + 1) // 2 if n % 2 else n // 2


def trace(n: int, length: int) -> tuple[list[int], str]:
    states = [n]
    bits = []
    for _ in range(length):
        bits.append(str(n % 2))
        n = step(n)
        states.append(n)
    return states, ''.join(bits)


def carry(word: str) -> int:
    value = 0
    for i, bit in enumerate(map(int, word)):
        value = 3**bit * value + bit * 2**i
    return value


def depth(n: int) -> int:
    return ((n + 1) & -(n + 1)).bit_length() - 1


def ternary_order(n: int) -> int:
    result = 0
    while n % 3 == 0:
        n //= 3
        result += 1
    return result


def check_fibres(checks: Checker) -> None:
    rewrite_ok = True
    for d in range(1, 30):
        v = '1' * d + '00'
        u = '0' + '1' * (d - 1) + '01'
        rewrite_ok &= carry(u) - carry(v) == 3**d
        length = len(v)
        residue = -carry(v) * pow(3**d, -1, 2**length) % 2**length
        n = residue + 2**length
        states, word = trace(n, length)
        smaller, replacement = trace(n - 1, length)
        rewrite_ok &= word == v and replacement == u and states[-1] == smaller[-1]
    checks.check('first-gap rewrite with actual guards', rewrite_ok)

    same_ok = extra_ok = True
    count = 0
    for d in range(4, 9):
        b = (5 * d + 2) // 3
        for g in range(1, 5):
            v = '1' * d + '0' + '1' * b + '0' * g
            length, ones = len(v), d + b
            base, modulus = carry(v), 3**ones
            for zeros_count in range(g + 2):
                for zeros in combinations(range(length), zeros_count):
                    word = ['1'] * length
                    for position in zeros:
                        word[position] = '0'
                    other = carry(''.join(word))
                    count += 1
                    if zeros_count == g + 1:
                        same_ok &= not (other > base and (other - base) % modulus == 0)
                    else:
                        extra_ok &= (other - base) % modulus != 0
    checks.check('twenty fibres have no improving equal-one-count replacement', same_ok)
    checks.check('twenty fibres have no congruent extra-one replacement', extra_ok)
    print(f'Competing finite words checked: {count}')


def check_mergers(checks: Checker) -> None:
    identity_ok = guards_ok = smaller_ok = True
    cases = 0
    for d in range(2, 9):
        for b in range(1, 7):
            for g in range(1, 4):
                v = '1' * d + '0' + '1' * b + '0' * g
                length, ones = len(v), d + b
                binary = 2**length
                residue = -carry(v) * pow(3**ones, -1, binary) % binary
                for q in range(4, 11):
                    modulus = 3**q
                    ternary = -3 * pow(4, -1, modulus) % modulus
                    n = residue + binary * (
                        (ternary - residue) * pow(binary, -1, modulus) % modulus
                    )
                    numerator = 2**q * (4 * n + 3)
                    quotient, remainder = divmod(numerator, modulus)
                    m = quotient - 1
                    u = '1' * q + '0' + '1' * (d + 1) + '00'
                    u += '1' * (b - 1) + '0' * g
                    cases += 1
                    identity_ok &= (
                        len(u) == length + q + 2
                        and u.count('1') == ones + q
                        and carry(u) - 2**(q + 2) * carry(v)
                        == 3**ones * (3**q - 3 * 2**q)
                    )
                    smaller_ok &= remainder == 0 and 0 < m < n
                    actual_v, word_v = trace(n, length)
                    actual_u, word_u = trace(m, len(u))
                    guards_ok &= (
                        word_v == v and word_u == u
                        and actual_v[-1] == actual_u[-1]
                    )
    checks.check('all 882 parameter cases constructed', cases == 882)
    checks.check('positive-carry replacement identity in the grid', identity_ok)
    checks.check('integral positive smaller seeds in the grid', smaller_ok)
    checks.check('actual full prefixes and common endpoint in the grid', guards_ok)
    n = 141
    d = depth(n)
    first, word = trace(n, d + 2)
    companion, _ = trace(2 * n + 1, d + 3)
    checks.check('dropping the first-gap guard loses the specified join',
                 word.startswith('1' * d + '00')
                 and first[-1] != companion[-1])
    n = 319
    alternative, word = trace(4 * n + 1, 3)
    checks.check('alternative companion has the guarded join and a unit endpoint',
                 n % 3 == 1 and (2 * n + 1) % 3 == 0
                 and (4 * n + 1) % 3 != 0
                 and word == '100' and alternative[-1] == step(n))


def check_terminal(checks: Checker, row: dict) -> None:
    n, word = row['seed'], row['word']
    states, actual = trace(n, len(word) + 4)
    checks.check(f'complete terminating word at {n}',
                 actual == word + '1010' and states[len(word):] == [1, 2, 1, 2, 1])
    scores = [3 * depth(x) - 2 * i for i, x in enumerate(states)]
    # Each later [1,2] cycle lowers both scores by four.
    selected = max(range(1, len(states)), key=lambda i: scores[i])
    checks.check(f'full-tail pd property and selected return at {n}',
                 scores[0] == max(scores) and depth(n) == row['depth']
                 and selected == row['return_time']
                 and states[selected] == row['return_seed']
                 and depth(states[selected]) == row['return_depth'])
    checks.check(f'ternary order and two-peak prefix at {n}',
                 ternary_order(n) == row['ternary_order']
                 and word.startswith('1111011111110'))
    if 'companion_predecessor' in row:
        m = row['companion_predecessor']
        smaller, replacement = trace(m, 19)
        u = '1' * 4 + '0' + '1' * 5 + '00' + '1' * 6 + '0'
        checks.check('named smaller merger with exact endpoint',
                     n % 81 == 60 and m == (64 * n - 33) // 81
                     and 0 < m < n and replacement == u
                     and smaller[-1] == states[13] == row['join_endpoint'])


def check_rigidity(checks: Checker, row: dict) -> None:
    n, u = row['seed'], row['word']
    v = '10' * row['alternating_repeats']
    length, ones = len(v), v.count('1')
    states, actual = trace(n, length)
    a, t = row['extra_ones'], row['carry_quotient']
    checks.check('full longer-word counterexample',
                 length == row['length'] and actual == u and states[-1] == 1
                 and u.count('1') == row['ones'] == ones + a
                 and '00' not in v
                 and carry(u) - carry(v) == 3**ones * t
                 and t == 1 - 3**a * n)
    large = 1 + 3**a * 2**length
    small = n + 2**length
    large_states, large_word = trace(large, length)
    small_states, small_word = trace(small, length)
    checks.check('scaled counterexample is an actual smaller replacement',
                 (large - t) // 3**a == small < large
                 and large_word == v and small_word == u
                 and large_states[-1] == small_states[-1])


def main() -> int:
    evidence_parser(__doc__).parse_args()
    data = json.loads(
        (Path(__file__).parent / 'assets' / 'prefix_mergers.json').read_text()
    )
    checks = Checker()
    rows = data.get('terminating_controls', [])
    counterexample = data.get('rigidity_counterexample', {})
    coverage_ok = (
        isinstance(rows, list) and len(rows) == 2
        and all(isinstance(row, dict) for row in rows)
        and [row.get('seed') for row in rows] == [492783, 25839]
        and all(
            isinstance(row.get('word'), str)
            and len(row['word']) == length
            and set(row['word']) <= {'0', '1'}
            for row, length in zip(rows, (130, 72))
        )
        and isinstance(counterexample, dict)
        and counterexample.get('seed') == 27
        and counterexample.get('length') == 70
        and counterexample.get('ones') == 41
        and counterexample.get('extra_ones') == 6
        and counterexample.get('carry_quotient') == -19682
        and isinstance(counterexample.get('word'), str)
        and len(counterexample['word']) == 70
        and set(counterexample['word']) <= {'0', '1'}
    )
    checks.check('required witness coverage and word domains', coverage_ok)
    if not coverage_ok:
        return checks.finish()
    check_fibres(checks)
    check_mergers(checks)
    for row in rows:
        check_terminal(checks, row)
    check_rigidity(checks, counterexample)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
