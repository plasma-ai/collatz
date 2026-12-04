"""Exact finite interfaces for the orthogonal carry-martingale exclusion.

Coverage: signed cycles through modulus 2^16; every suffix through ten bits
for five peripheral permutation pairs; actual tail witnesses and controls.
Integer/rational arithmetic, no numerical solver. The general support lemma
and the all-dimensional theorem remain mathematical proof obligations.
"""

from collections import deque
from fractions import Fraction

from tools import Checker, evidence_parser


def state(n, modulus):
    value = [0] * modulus
    drift = [modulus - 1] + [-1] * (modulus - 1)
    for digit in bin(n)[3:]:
        bit = int(digit)
        following = [0] * modulus
        for j, coordinate in enumerate(value):
            following[(2 * j + 1 - bit) % modulus] = coordinate
        value = [x + (2 * bit - 1) * v for x, v in zip(following, drift)]
    return value


def pairing(a, b):
    return sum(x * y for x, y in zip(a, b))


def carry_graph(modulus):
    initial = (2, 0, 0)
    seen = {initial}
    todo = deque([initial])
    edges = []
    inverse = pow(2, -1, modulus)
    while todo:
        old = todo.popleft()
        h, u, v = old
        for bit in (0, 1):
            output = (3 * bit + h) % 2
            following = ((3 * bit + h) // 2,
                         inverse * (u - 1 + output) % modulus,
                         inverse * (v - 1 + bit) % modulus)
            wu = modulus * modulus * (u == 0) - modulus
            wv = modulus * modulus * (v == 0) - modulus
            reward = (2 * output - 1) * wu - (2 * bit - 1) * wv
            edges.append((old, following, bit, reward))
            if following not in seen:
                seen.add(following)
                todo.append(following)
    return seen, edges


def signed_cycles(checker):
    for length in range(3, 17):
        modulus = 1 << length
        residue = 1
        seen = set()
        carry_sum = 0
        while residue not in seen:
            seen.add(residue)
            carry = (3 * residue - 1) // modulus
            carry_sum += carry
            residue = 3 * residue - carry * modulus
        expected = {r for r in range(1, modulus) if r % 8 in (1, 3)}
        checker.check(f'length {length}: complete signed cycle',
                      residue == 1 and seen == expected
                      and len(seen) == 1 << (length - 2)
                      and carry_sum == (1 << (length - 2)) - 1
                      and carry_sum % 2 == 1)


def peripheral_examples(checker):
    witnesses = ((5, 40, 50), (7, 18, 91), (11, 38, 231),
                 (13, 80, 442), (17, 164, 748))
    for modulus, witness, expected_gap in witnesses:
        vertices, edges = carry_graph(modulus)
        incoming = dict.fromkeys(vertices, 0)
        outgoing = {s: [] for s in vertices}
        for old, following, bit, reward in edges:
            incoming[following] += 1
            outgoing[old].append((following, bit, reward))
        checker.check(f'modulus {modulus}: balanced graph and centered rewards',
                      len(vertices) == 3 * modulus
                      and all(n == 2 for n in incoming.values())
                      and all(len(es) == 2 and sum(e[2] for e in es) == 0
                              for es in outgoing.values()))
        variance = Fraction(sum(r * r for _, _, _, r in edges), 2 * len(vertices))
        checker.check(f'modulus {modulus}: positive stationary variance', variance > 0)
        drift = [modulus - 1] + [-1] * (modulus - 1)
        bound = pairing(drift, drift)
        gap = pairing(drift, state(3 * witness + 2, modulus)) - pairing(drift, state(witness, modulus))
        checker.check(f'modulus {modulus}: actual odd-tail counterexample',
                      gap == expected_gap and gap > bound)
        for length in range(1, 11):
            total_mean = total_square = total_variation = 0
            expansion_holds = True
            for residue in range(1 << length):
                numeral = (1 << length) + residue
                current = (2, 0, 0)
                total = variation = 0
                for i in range(length):
                    bit = (residue >> i) & 1
                    following, _, reward = next(e for e in outgoing[current] if e[1] == bit)
                    total += reward
                    variation += reward * reward
                    current = following
                carry, u, _ = current
                top = state(3 + carry, modulus)
                terminal = modulus * top[u] - sum(top)
                actual = pairing(drift, state(3 * numeral + 2, modulus)) - pairing(drift, state(numeral, modulus))
                expansion_holds = expansion_holds and total + terminal == actual
                total_mean += total
                total_square += total * total
                total_variation += variation
            checker.check(f'modulus {modulus}, length {length}: actual martingale',
                          expansion_holds and total_mean == 0
                          and total_square == total_variation)


def controls(checker):
    def shortcut(n, multiplier, offset):
        return (multiplier * n + offset) // 2 if n & 1 else n // 2
    checker.check('bounded 3x-1 and 5x+1 controls',
                  [shortcut(n, 3, -1) for n in (5, 7, 10)] == [7, 10, 5]
                  and [shortcut(n, 5, 1) for n in (1, 3, 8, 4, 2)] == [3, 8, 4, 2, 1])


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    try:
        signed_cycles(checker)
        peripheral_examples(checker)
        controls(checker)
    except (ValueError, TypeError, IndexError, ArithmeticError, StopIteration) as error:
        checker.check('execution', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
