"""Check the closed discrepancy certificate and finite relaxed-model witnesses.

From the repository root: uv run --no-sync python -O <this path>.
Default and --quick both run the complete finite checks, normally under
ten seconds and below 1 GiB. Inputs are assets/small_boundary.json, Python's
standard library and the repository tools package. No cached output is read.
The written induction, Haar flow and common countable union supply the
infinite conclusion; the finite guard screen does not replace those proofs.
"""

import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise ValueError(message)


def admissible(delta, h, last):
    return (delta >= 0 and last in (0, 1) and h >= 0
            and h <= (7 if last else 5) * 2**delta - 2
            and (h == 0 if delta == 0 else h % 2 == 1))


def predecessors(state):
    delta, h, gap = state
    numerator = 3 * h - 2**delta + 1
    result = set()
    for f in range(delta + gap + 1):
        previous_delta = delta + gap - f
        divisor = 2**(f + 1)
        if numerator % divisor:
            continue
        previous_h = numerator // divisor
        for last in ((0,) if gap else (0, 1)):
            candidate = (previous_delta, previous_h, last)
            if admissible(*candidate):
                result.add(candidate)
    return result


def certificate():
    path = Path(__file__).parent / 'assets' / 'small_boundary.json'
    data = json.loads(path.read_text())
    seeds = {(delta, h, 0) for delta in (1, 2)
             for h in range(3, 5 * 2**delta - 1, 2)}
    rows = data['closed_states']
    states = {tuple(row['state']) for row in rows}
    require(len(states) == len(rows) == 22, 'certificate size or duplicate state')
    require(set(map(tuple, data['seeds'])) == seeds, 'wrong forbidden seeds')
    require(seeds <= states, 'missing forbidden boundary state')
    for row in rows:
        state = tuple(row['state'])
        require(admissible(*state) and state[:2] != (0, 0), 'invalid closed state')
        actual = predecessors(state)
        require(actual == set(map(tuple, row['predecessors'])), 'wrong predecessor row')
        require(actual <= states, 'certificate is not backward closed')
    return len(states)


def source_pool(bound):
    paths = []
    for source in range(1, bound + 1):
        x, p, t = source, 0, 0
        seen, path = {}, []
        while x not in seen:
            require(t < 10000, 'unresolved source pool')
            seen[x] = (p, t)
            path.append((x, p, t))
            bit = x & 1
            x = (3 * x + 1) // 2 if bit else x // 2
            p += bit
            t += 1
        old_p, old_t = seen[x]
        require(3**(p - old_p) < 2**(t - old_t), 'cycle does not attenuate')
        paths.append(path)
    return paths


def fixed_coordinates():
    three = source_pool(7)
    states = {x for path in three for x, _, _ in path}
    require(max(states) == 26 and 25 not in states, 'three-coordinate pool')
    clocks = {z: max(F(3**p, 2**t) for path in three for x, p, t in path if x == z)
              for z in (7, 13)}
    require(clocks == {7: F(1), 13: F(27, 16)}, 'small boundary clocks')
    seven = source_pool(11)
    states_seven = {x for path in seven for x, _, _ in path}
    require(max(states_seven) == 26 and 15 not in states_seven, 'unit-coordinate pool')
    for n, word, expected in ((3, '1101', F(13, 2)), (7, '111011', F(61, 2))):
        x = F(n)
        for index, letter in enumerate(word):
            require(x.denominator == 1, 'earlier fractional branch')
            if index < len(word) - 1:
                require(x.numerator % 2 == int(letter), 'earlier parity failure')
            x = (3 * x + 1) / 2 if letter == '1' else x / 2
        require(x == expected, 'wrong first fractional endpoint')
    return True


def affine(word):
    carry = 0
    for i, letter in enumerate(word):
        if letter == '1':
            carry = 3 * carry + 2**i
    return len(word), word.count('1'), carry


def direct_guards():
    originals = set()
    for blocks in product((2, 3), repeat=3):
        word = ''.join('1' * d + '0' for d in blocks)
        originals.update(word[:t] for t in range(1, len(word) + 1))
    heads = [affine('1' + ''.join(tail)) for length in range(1, 15)
             for tail in product('01', repeat=length - 1)]
    tested = 0
    for word in originals:
        t, odd, carry = affine(word)
        endpoint_numerator = 3**odd * 3 + carry
        for length, count, incoming_carry in heads:
            if 3**count * 2**t <= 3**odd * 2**length:
                continue
            tested += 1
            full_numerator = 2**length * endpoint_numerator - 2**t * incoming_carry
            require(full_numerator % 3**count != 0, 'guarded dense gain at ternary three')
    return len(originals), len(heads), tested


def rational_sums():
    coefficients = (F(0), F(3, 5), F(12, 5))
    for delta in range(3, 16):
        d = 2**delta
        total = sum((coefficients[h % 3] for h in range(1, 5 * d - 1, 2)), F(0))
        correction = F(7, 5) if delta % 2 else F(1)
        require(total == F(5, 2) * d - correction, 'residue coefficient sum')
    return F(3, 5) * (F(1, 4) + F(1, 16)) + F(5, 8)


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    checker.check('complete backward-closed small-boundary certificate', certificate() == 22)
    checker.check('finite source pools and exact first forward parity failures', fixed_coordinates())
    checker.check('direct full-guard screen in the stated finite domain',
                  direct_guards() == (35, 16383, 64854))
    checker.check('exact residue sums and the uniform union bound', rational_sums() == F(13, 16))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
