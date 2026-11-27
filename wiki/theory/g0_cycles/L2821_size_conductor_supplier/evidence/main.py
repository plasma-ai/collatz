"""Exact counterexample to L2821's native half-count supplier.

From the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2821_size_conductor_supplier/evidence/main.py

Full and --quick check the same domain: all 74 literal source phases,
both full conductor formulas, and all 3110 possible odd target minima
for 37 steps each. Standard-library exact integers and tools.Checker;
normally a few seconds. No external data or cached output is read.
The written product bound supplies completeness of the finite target
range. This is author evidence, not independent review or an ordinary
cycle exclusion. Every obligation remains active under python -O.
"""

from math import gcd

from tools import Checker, evidence_parser

U = (1, 1, 1, 2, 1, 2, 1, 1, 5, 4, 1, 1, 1, 1, 1, 1, 1, 5, 1,
     1, 2, 1, 1, 2, 2, 1, 1, 1, 2, 1, 1, 2, 2, 1, 4, 1, 1)
V = (1, 1, 1, 3, 4, 4, 1, 1, 1, 1, 1, 2, 1, 2, 1, 4, 2, 1, 1,
     3, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 1, 2, 1, 2)


def need(condition, message):
    if not condition:
        raise ValueError(message)


def edge(x):
    y = 3*x + 125
    exponent = 0
    while y % 2 == 0:
        y //= 2
        exponent += 1
    need(exponent > 0 and y > 0 and y % 2 == 1, 'positive literal odd edge')
    return y, exponent


def carry(word):
    return sum(3**(len(word)-1-i) * 2**sum(word[:i]) for i in range(len(word)))


def source_hypotheses():
    x = 899
    phases, word = [], []
    for _ in range(75):
        if x in phases:
            need(x == 899, 'source returns to its original phase')
            break
        phases.append(x)
        x, exponent = edge(x)
        word.append(exponent)
    else:
        raise ValueError('source did not close in its claimed period')
    need(len(phases) == len(set(phases)) == 74, 'actual primitive odd period')
    need(sum(word) == 118, 'source clock')
    need((min(phases), max(phases)) == (899, 181729), 'whole source extrema')
    need(U != V and len(U) == len(V) == 37, 'distinct equal-length halves')
    need(sum(U) == sum(V) == 59, 'equal half clocks')
    cut = next(i for i in range(74) if tuple(word[i:] + word[:i]) == U + V)
    phases = phases[cut:] + phases[:cut]
    for i, exponent in enumerate(U + V):
        need(3*phases[i] + 125 == phases[(i+1) % 74] * 2**exponent,
             'every displayed literal source edge')
    need((phases[0], phases[37]) == (28211, 24211), 'displayed cut phases')
    cu, cv = carry(U), carry(V)
    D, E = 2**59 - 3**37, 2**59 + 3**37
    need((D, E) == (126176846412426125, 1026744658194420851), 'half factors')
    need(D > 0 and cu-cv == -32*E, 'complete plus-factor cancellation')
    need(125*cu == 2**59*phases[37] - 3**37*phases[0], 'first half equation')
    need(125*cv == 2**59*phases[0] - 3**37*phases[37], 'second half equation')
    need(D // gcd(D, cu+cv) == 125, 'full half-formula conductor')
    full_D = 2**118 - 3**74
    need(full_D // gcd(full_D, carry(U+V)) == 125, 'full direct conductor')
    need(gcd(899, 125) == 1 and min(phases) > 3*125, 'unit minimum and full denominator')


def all_possible_targets():
    bound = 6221
    need((3*bound+125)**37 < 2**59*bound**37, 'strict exact minimum bound')
    count, closing = 0, {}
    for seed in range(1, bound, 2):
        count += 1
        x, clock = seed, 0
        for _ in range(37):
            x, exponent = edge(x)
            clock += exponent
        if x == seed:
            closing[seed] = clock
        need(x != seed or clock != 59, 'no admitted target of counts (37,59)')
    need(count == 3110, 'complete odd minimum range')
    need(closing == {1: 259, 25: 111, 125: 74}, 'exact returning fixed-point controls')


def changed_count_control():
    phases = (575, 925, 725)
    word = (1, 2, 2)
    for i, exponent in enumerate(word):
        need(edge(phases[i]) == (phases[(i+1) % 3], exponent), 'literal changed-count target')
    need(len(set(phases)) == 3 and sum(word) == 5, 'different target count cell')
    need(125 // gcd(125, phases[0]) == 5, 'full smaller target conductor')


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    for test in (source_hypotheses, all_possible_targets, changed_count_control):
        try:
            test()
        except (ArithmeticError, ValueError, StopIteration) as error:
            checks.check(test.__name__, False, str(error))
        else:
            checks.check(test.__name__, True)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
