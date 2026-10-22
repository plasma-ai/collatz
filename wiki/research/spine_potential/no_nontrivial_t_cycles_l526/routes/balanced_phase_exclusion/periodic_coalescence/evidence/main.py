#!/usr/bin/env python3
"""Exact finite construction tests for periodic coalescence and basin kernels.

Run with uv run --no-sync python followed by this path, from the repository
root. Uses integers, Fraction, tools and the public L973 evidence helpers;
writes nothing and takes under ten seconds. The evidence index states the
finite domains and the written reductions beyond finite clocks. These
checks do not prove an integer cycle exclusion or a total constructor.
"""

import runpy
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from tools import Checker, evidence_parser

WIKI = Path(__file__).resolve().parents[7]
LOCAL = runpy.run_path(
    str(WIKI / 'theory/g0_cycles/L973_separator_clock_transfer/evidence/main.py')
)
literal = LOCAL['literal']
carry = LOCAL['carry']
inverse = LOCAL['inverse']
block_words = LOCAL['block_words']
transferred_debt = LOCAL['transferred_debt']
KERNEL = runpy.run_path(
    str(Path(__file__).resolve().parent / 'util/basin_kernel_checks.py')
)


def fixed(word):
    return Fraction(carry(word), 2 ** len(word) - 3 ** sum(word))


def guarded(start, word):
    """Literal rational branches, retaining odd denominators and parity."""
    values = [Fraction(start)]
    for bit in word:
        x = values[-1]
        if x.denominator % 2 == 0 or x.numerator % 2 != bit:
            raise ValueError('false rational parity guard')
        values.append((3 * x + 1) / 2 if bit else x / 2)
    return values


def inherited_controls(check):
    signed = offset_detected = False
    transition = True
    for n, m in ((369, 368), (63, 62), (27, 26), (3, 1), (1, 2)):
        xs, bs = literal(n, 12)
        ys, cs = literal(m, 12)
        for i, (b, c) in enumerate(zip(bs, cs, strict=True)):
            debt, next_debt = xs[i] - ys[i], xs[i + 1] - ys[i + 1]
            transition &= 2 * next_debt == 3**c * debt + (b - c) * (2 * xs[i] + 1)
            transition &= debt % 2 == (b - c) % 2
            offset_detected |= 2 * next_debt != 3**c * debt + (b - c) * 2 * xs[i]
            signed |= debt < 0
    check.check(
        'literal signed difference and indispensable offset',
        transition and signed and offset_detected,
    )

    negatives, negative_word = literal(-17, 11)
    check.check(
        'trivial, signed and transient controls retain physical clocks',
        literal(1, 2) == ([1, 2, 1], (1, 0))
        and literal(3, 5) == ([3, 5, 8, 4, 2, 1], (1, 1, 0, 0, 0))
        and negatives[-1] == -17
        and sum(negative_word) == 7
        and carry(negative_word) == 2363
        and 2**11 - 3**7 == -139,
    )

    clocks = {}
    for start in range(1, 28):
        x, count = start, 0
        for time in range(1000):
            if x == 1:
                clocks[start] = (time, count)
                break
            count += x % 2
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        else:
            raise RuntimeError('first-hit control did not reach its certified cycle')
    phases = {n: 2 * k - t for n, (t, k) in clocks.items()}
    check.check(
        '27: exact first-hit certificate for the all-time equal-count obstruction',
        clocks[27] == (70, 41)
        and phases[27] == 12
        and min(phases[n] for n in range(1, 27)) == -4
        and max(phases[n] for n in range(1, 27)) == 0,
    )

    xs, a_word = literal(369, 9)
    ys, b_word = literal(368, 9)
    a = tuple(i for i, bit in enumerate(a_word) if bit)
    b = tuple(i for i, bit in enumerate(b_word) if bit)
    debt, debts = Fraction(0), [Fraction(0)]
    for ai, bi in zip(reversed(a), reversed(b), strict=True):
        debt = (debt + 2**bi - 2**ai) / 3
        debts.append(debt)
    check.check(
        '369 to 368 retains signed carry repair at time nine',
        xs[-1] == ys[-1] == 20
        and a == (0, 2, 8)
        and b == (4, 5, 6)
        and carry(a_word) == 277
        and carry(b_word) == 304
        and debts == [0, -64, -12, 1],
    )

    strict, enlarged = [], []
    literal_cuts = True
    for cut in range(6):
        suffix_positions = set(range(cut + 1, 6)) | {7}
        for bound, result in ((cut, strict), (min(suffix_positions), enlarged)):
            origins = set()
            for earlier in combinations(range(bound), cut):
                positions = suffix_positions | set(earlier)
                candidate = tuple(int(i in positions) for i in range(8))
                origin = inverse(182, candidate)
                if origin.denominator == 1 and 0 < origin < 63:
                    values, bits = literal(int(origin), 8)
                    literal_cuts &= (
                        bits == candidate and values[-1] == 182 and sum(bits) == 6
                    )
                    origins.add(int(origin))
            result.append(sorted(origins))
    xs, old = literal(63, 8)
    ys, new = literal(62, 8)
    check.check(
        'all six enlarged cuts coincide; only strict cut zero succeeds',
        literal_cuts
        and strict == [[62], [], [], [], [], []]
        and enlarged == [[62]] * 6
        and old == (1, 1, 1, 1, 1, 1, 0, 0)
        and new == (0, 1, 1, 1, 1, 1, 0, 1)
        and xs[-1] == ys[-1] == 182
        and xs[1] == 95
        and ys[1] == 31,
    )

    w, v = (1, 1, 1, 0, 0), (0, 1, 1, 0, 1)
    n = fixed(w)
    current, starts = n, []
    for _ in range(4):
        current = inverse(current, v)
        starts.append(current)
    check.check(
        'rational collision and repeated inverse retain their different boundaries',
        n == Fraction(19, 5)
        and fixed(v) == Fraction(46, 5)
        and guarded(n - 1, v) == [Fraction(t, 5) for t in (14, 7, 13, 22, 11, 19)]
        and guarded(fixed(v), v)[-1] == fixed(v)
        and starts
        == [
            Fraction(14, 5),
            Fraction(218, 135),
            Fraction(766, 3645),
            Fraction(-143158, 98415),
        ],
    )
    changed = v + w
    check.check(
        'marked rational increase can accompany a smaller cycle minimum',
        fixed(changed) == Fraction(370, 59) > fixed(w + w)
        and min(guarded(fixed(changed), changed))
        == Fraction(185, 59)
        < min(guarded(fixed(w + w), w + w))
        == Fraction(19, 5),
    )

    check.check(
        'divided local candidates keep their extra odd step and doubling trap',
        guarded(Fraction(3, 5), (1, 1, 1, 0, 1))
        == [Fraction(z, 5) for z in (3, 7, 13, 22, 11, 19)]
        and literal(29, 3) == ([29, 44, 22, 11], (1, 0, 0))
        and literal(9, 3) == ([9, 14, 7, 11], (1, 0, 1))
        and all((2 * 2**j * 3 - 5) % 3 != 0 for j in range(6))
        and all((2 * 2**j * 9 - 1) % 3 != 0 for j in range(6)),
    )

    family = True
    for depth in (1, 3, 43, 45, 61):
        n, m = 7 * 2**depth - 1, 7 * 2**depth - 2
        xs, bs = literal(n, depth + 2)
        ys, cs = literal(m, depth + 2)
        family &= bs == (1,) * depth + (0, 0) and cs == (0,) + (1,) * (depth - 1) + (
            0,
            1,
        )
        family &= xs[-1] == ys[-1] and m % 3 == 0 and (7 * 3**depth - 1) % 8 == 4
        family &= xs[depth - 1] == 14 * 3 ** (depth - 1) - 1
        for j in range(9):
            y = 2**j * m
            family &= (2 * y - 1) % 3 != 0 and literal(2 * y, 1)[0][-1] == y
    check.check('actual local family retains its permanent doubling trap', family)


def safe_options(y, c, upper):
    options = []
    exponent = 1
    while 2**exponent * y - c < 3 * upper:
        origin, remainder = divmod(2**exponent * y - c, 3)
        if remainder == 0 and 0 < origin < upper and origin % 2 and origin % 3:
            options.append((origin, exponent))
        exponent += 1
    return options


def smallest_safe(y, c):
    for exponent in range(1, 65):
        origin, remainder = divmod(2**exponent * y - c, 3)
        if remainder == 0 and origin > 0 and origin % 2 and origin % 3:
            return origin, exponent
    raise RuntimeError('finite selector control found no safe branch')


def selector_checks(check):
    y, x, old_clock, new_clock = 11, 49, 0, 0
    rows, no_safe_branch = [], []
    guards = differences = True
    for i in range(9):
        previous, a = ((31, 1), (19, 1), (49, 3))[i % 3]
        options = safe_options(y, 5, previous)
        if not options:
            no_safe_branch.append(i + 1)
        z, exponent = max(options) if options else smallest_safe(y, 5)
        values, bits = literal(z, exponent, 5)
        guards &= values[-1] == y and bits == (1,) + (0,) * (exponent - 1)
        differences &= 3 * (previous - z) == (2**a - 2**exponent) * x + 2**exponent * (
            x - y
        )
        old_clock += a
        new_clock += exponent
        rows.append((previous, z, a, exponent, old_clock, new_clock, max(values)))
        x, y = previous, z
    expected = [
        (31, 13, 1, 2, 1, 2, 22),
        (19, 7, 1, 1, 2, 3, 13),
        (49, 17, 3, 3, 5, 6, 28),
        (31, 89, 1, 4, 6, 10, 136),
        (19, 473, 1, 4, 7, 14, 712),
        (49, 629, 3, 2, 10, 16, 946),
        (31, 3353, 1, 4, 11, 20, 5032),
        (19, 4469, 1, 2, 12, 22, 6706),
        (49, 5957, 3, 2, 15, 24, 8938),
    ]
    check.check(
        'safe selector: actual guards and signed transitions through three periods',
        guards and differences,
    )
    check.check(
        'safe selector: exact values, both clocks and intermediate maxima',
        rows == expected and no_safe_branch[0] == 4,
    )
    check.check(
        'selector seed keeps its two-step shift and its actual coalescence',
        literal(44, 2, 5) == ([44, 22, 11], (0, 0))
        and literal(44, 3, 5)[0][-1] == literal(49, 3, 5)[0][-1] == 19
        and literal(11, 1, 5)[0][-1] == 19,
    )


def return_certificate(check):
    paths = {
        1: (1, 4, 2, 1),
        3: (3, 7, 13, 22, 11, 19),
        5: (5, 10, 5),
        7: (7, 13, 22, 11, 19),
        9: (9, 16, 8, 4),
        11: (11, 19),
        13: (13, 22, 11, 19),
        15: (15, 25, 40, 20, 10),
        17: (17, 28, 14, 7, 13, 22, 11, 19),
    }
    cycles = ((1, 4, 2), (5, 10), (19, 31, 49, 76, 38))
    cyclic_states = {x for cycle in cycles for x in cycle}
    valid = set(paths) == set(range(1, 19, 2))
    for cycle in cycles:
        values, _ = literal(cycle[0], len(cycle), 5)
        valid &= tuple(values) == cycle + cycle[:1]
    for start, path in paths.items():
        values, _ = literal(start, len(path) - 1, 5)
        valid &= tuple(values) == path and path[-1] in cyclic_states
    ancestors = {}
    for target in (7, 3, 17):
        valid &= target not in cyclic_states
        ancestors[target] = {
            start for start, path in paths.items() if target in path[1:]
        }
    check.check(
        'all-clock separator certificate covers every boundary and its full tail',
        valid and ancestors == {7: {3, 17}, 3: set(), 17: set()},
    )


def padding_rows(word, c, seed):
    p, q, s = 2 ** len(word), 3 ** sum(word), c * carry(word)
    current, elapsed = seed, 0
    rows = []
    for _ in range(3):
        choices = [t for t in range(2 * q // 3) if (p * 2**t * current - s) % q == 0]
        if not choices:
            raise RuntimeError('padding control has no legal current-endpoint exponent')
        t = choices[0]
        whole = word + (0,) * t
        origin = inverse(current, whole, c)
        if origin.denominator != 1 or origin <= 0:
            raise ValueError('padding control has a nonpositive or nonintegral origin')
        values, bits = literal(int(origin), len(whole), c)
        if bits != whole or values[-1] != current:
            raise ValueError('padding control lost actual parity or endpoint')
        elapsed += len(whole)
        rows.append((t, int(origin), elapsed, max(values)))
        current = int(origin)
    return rows


def padding_checks(check):
    check.check(
        'current-endpoint rational padding: three words, clocks and maxima',
        padding_rows((1, 1, 1, 0, 0), 5, 14)
        == [
            (13, 135923, 18, 458752),
            (7, 20620019, 30, 69592576),
            (17, 3203208450803, 52, 10810828521472),
        ],
    )
    check.check(
        'current-endpoint padding retains the trivial phase-two exception',
        padding_rows((0, 1), 1, 1) == [(1, 2, 3, 2), (0, 2, 5, 2), (0, 2, 7, 2)],
    )


def inverse_prefix_certificate(endpoint, c):
    """Exhaust the finite budget: at most two E edges before five O edges."""
    stack = [(endpoint, 0, 0, '')]
    leaves, reached_five, maximum_odd = [], [], 0
    while stack:
        z, even, odd, path = stack.pop()
        maximum_odd = max(maximum_odd, odd)
        if odd == 5:
            reached_five.append(path)
            continue
        children = []
        if even < 2:
            children.append((2 * z, even + 1, odd, path + '0'))
        previous, remainder = divmod(2 * z - c, 3)
        if remainder == 0 and previous > 0:
            children.append((previous, even, odd + 1, path + '1'))
        if not children:
            leaves.append((path, odd, z * pow(c, -1, 3) % 3))
        stack.extend(children)
    return sorted(leaves), reached_five, maximum_odd


def renewal_checks(check):
    word = (1,) * 42 + (0,) * 25 + (1,) * 2 + (0,) * 2
    base = fixed(word)
    c = base.denominator
    values, bits = literal(base.numerator, len(word), c)
    n, x = values[68], values[41]
    reference = (
        c == 1376412339251211373967
        and n == 4134904221715128735571
        and x == 51400886391582713159045970811
        and bits == word
        and values[-1] == values[0]
        and len(word) == 71
        and sum(word) == 44
    )
    old_first, _ = block_words(2, 26, 0)
    old_second, _ = block_words(42, 3, 0)
    reference &= inverse(n, old_first, c) == x and inverse(x, old_second, c) == n
    reference &= literal(n, 3, c)[1] == (1, 0, 0)
    reference &= literal(n - c, 3, c)[1] == (0, 0, 1)
    reference &= literal(n, 3, c)[0][-1] == literal(n - c, 3, c)[0][-1]
    check.check(
        '71-step rational reference and unit seed are actual guarded paths', reference
    )

    candidates = {}
    accepted_guards = True
    for t in range(26):
        debt = transferred_debt(2, 26, t, c, c)
        origin = x - debt
        if debt.denominator == 1 and origin > 0:
            _, new = block_words(2, 26, t)
            xs, bs = literal(int(origin), len(new), c)
            accepted_guards &= bs == new and xs[-1] == n - c and len(new) == 27
            accepted_guards &= max(xs) == (3 * origin + c) / 2
            candidates[t] = (debt, int(origin))
    expected_debts = {3: 8388608, 9: 7471104, 15: 7456768, 21: 7456544}
    check.check(
        'all first-separator choices: four actual positive integer numerator origins',
        accepted_guards
        and {t: d / c for t, (d, _) in candidates.items()} == expected_debts,
    )

    expected_leaves = {
        3: ([('00', 0, 0)], 0, 237),
        9: ([('0011', 2, 1), ('100', 1, 1), ('1010', 2, 0)], 2, 173),
        15: ([('00', 0, 1), ('010111', 4, 0)], 4, 172),
        21: ([('00', 0, 0)], 0, 153),
    }
    single = prefix = inequalities = True
    epsilon = Fraction(2, 3) ** 41
    for t, (debt, origin) in candidates.items():
        delta = debt / c
        h = Fraction(2**44, 3**42) * delta
        inequalities &= Fraction(2**26, 9) < delta <= 2**23 and 1 < h < Fraction(3, 2)
        inequalities &= 0 < epsilon < Fraction(1, 4)
        expected = (h, h - Fraction(4, 3) * (1 - epsilon), h - 2 * (1 - epsilon))
        for q in range(3):
            next_debt = transferred_debt(42, 3, q, debt, c)
            single &= next_debt / c == expected[q] and next_debt.denominator > 1
            _, new = block_words(42, 3, q)
            single &= inverse(origin, new, c) == n - next_debt
        leaves, reached, maximum = inverse_prefix_certificate(origin, c)
        wanted, wanted_maximum, residue = expected_leaves[t]
        prefix &= leaves == wanted and not reached and maximum == wanted_maximum
        prefix &= origin * pow(c, -1, 243) % 243 == residue
    check.check(
        'second separator rejects all three single transfers for all four incoming debts',
        single and inequalities and len(candidates) == 4,
    )
    check.check(
        'complete two-even-step prefix certificates reject every redistributed next word',
        prefix and len(candidates) == 4,
    )

    xs, old = literal(37, 5)
    ys, new = literal(35, 5)
    check.check(
        'accepted integer separator transfer retains its intermediate overshoot',
        old == (1, 0, 0, 0, 1)
        and new == (1, 1, 0, 0, 0)
        and xs == [37, 56, 28, 14, 7, 11]
        and ys == [35, 53, 80, 40, 20, 10]
        and [a - b for a, b in zip(xs, ys, strict=True)] == [2, 3, -52, -26, -13, 1],
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    inherited_controls(check)
    selector_checks(check)
    return_certificate(check)
    padding_checks(check)
    renewal_checks(check)
    KERNEL['run'](check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
