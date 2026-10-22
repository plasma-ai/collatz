#!/usr/bin/env python3
"""Exact finite controls for L974; the proof supplies the unbounded result.

Run from the repository root with uv run --no-sync python and this path.
Uses integer arithmetic and tools.Checker, writes nothing, and normally
takes under ten seconds. Tests all binary residues through depth eight,
all unit ternary residues through depth six, their actual inverse words,
and closure formulas. It does not test or assert basin kernel finiteness.
"""

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def trace(x, length):
    values, bits = [x], []
    for _ in range(length):
        bits.append(x % 2)
        x = step(x)
        values.append(x)
    return values, tuple(bits)


def binary_restriction(a, c, digit):
    d = a * digit + c
    if d % 2:
        return 3 * a, (3 * d + 1) // 2
    return a, d // 2


def unit_predecessor(y):
    if y <= 0 or y % 3 == 0:
        raise ValueError('positive ternary unit required')
    for clock in range(1, 5):
        numerator = 2**clock * y - 1
        if numerator % 3 == 0 and numerator % 9 != 0:
            return numerator // 3, clock
    raise RuntimeError('the stated four-clock inverse construction failed')


def unit_word(k, r):
    if k < 1 or not 0 < r < 3**k or r % 3 == 0:
        raise ValueError('a unit ternary restriction is required')
    y, blocks = r, []
    for _ in range(k):
        y, clock = unit_predecessor(y)
        blocks.append((1,) + (0,) * (clock - 1))
    return y, tuple(bit for block in reversed(blocks) for bit in block)


def state_word(e, c, k, endpoint):
    if e < 1 or not 0 < c < 3**e or c % 3 == 0:
        raise ValueError('initial unit state required')
    if k < 0 or not 0 < endpoint < 3 ** (e + k) or endpoint % 3 == 0:
        raise ValueError('target unit state at the same or a higher level required')
    z, blocks = endpoint, []
    for _ in range(k):
        z, clock = unit_predecessor(z)
        blocks.append((1,) + (0,) * (clock - 1))
    modulus, order = 3**e, 2 * 3 ** (e - 1)
    for padding in range(2 * e, 2 * e + order):
        if (2**padding * z - c) % modulus == 0:
            break
    else:
        raise RuntimeError('unit address could not be reached by doubling')
    origin = (2**padding * z - c) // modulus
    word = (0,) * padding + tuple(bit for block in reversed(blocks) for bit in block)
    return origin, word


def run(check):
    offsets = (0, 1, 2, 7, 31)
    forward = bounds = True
    residue_count = 0
    for depth in range(9):
        for residue in range(2**depth):
            reference, bits = trace(residue, depth)
            k, c = sum(bits), reference[-1]
            bounds &= (k == 0 and c == residue == 0) or (
                k >= 1 and 0 < c < 3**k and c % 3 != 0
            )
            for n in offsets:
                values, lifted_bits = trace(residue + 2**depth * n, depth)
                forward &= lifted_bits == bits and values[-1] == 3**k * n + c
            residue_count += 1
    check.check('all 511 binary residues have their literal normalized word', forward)
    check.check(
        'normalization has the claimed unit bounds', bounds and residue_count == 511
    )

    accepted = clocks = true_words = True
    residue_count = 0
    for k in range(1, 7):
        for r in range(1, 3**k):
            if r % 3 == 0:
                continue
            s, word = unit_word(k, r)
            length = len(word)
            accepted &= 0 < s < 2**length and sum(word) == k
            clocks &= k <= length <= 4 * k
            for n in offsets:
                values, bits = trace(s + 2**length * n, length)
                true_words &= (
                    bits == word and min(values) > 0 and values[-1] == 3**k * n + r
                )
            residue_count += 1
    check.check(
        'all 728 unit restrictions have admissible binary origins',
        accepted and residue_count == 728,
    )
    check.check('every constructed clock lies in the proved range', clocks)
    check.check('every lifted word has its stated parities and endpoint', true_words)

    local = True
    clock_values = set()
    for y in range(1, 730):
        if y % 3 == 0:
            continue
        predecessor, clock = unit_predecessor(y)
        clock_values.add(clock)
        local &= (
            predecessor > 0
            and predecessor % 2 == 1
            and predecessor % 3 != 0
            and trace(predecessor, clock)[0][-1] == y
        )
    check.check(
        'unit inverse keeps positivity and avoids the ternary trap',
        local and clock_values == {1, 2, 3, 4},
    )
    check.check(
        'four-step boundary witness and its complete two-odd word',
        unit_predecessor(7) == (37, 4) and unit_word(2, 7) == (49, (1, 0, 1, 0, 0, 0)),
    )
    check.check(
        'short and retimed boundary words',
        unit_word(1, 1) == (1, (1, 0))
        and unit_word(1, 2) == (1, (1,))
        and unit_word(2, 5) == (17, (1, 0, 1, 0, 0)),
    )

    closure = coefficient_checks = literal_one = True
    for k in range(1, 7):
        a = 3**k
        for c in range(1, a):
            if c % 3 == 0:
                continue
            for digit in (0, 1):
                a1, c1 = binary_restriction(a, c, digit)
                closure &= a1 in (a, 3 * a) and 0 < c1 < a1 and c1 % 3 != 0
                for n in offsets:
                    coefficient_checks &= step(a * (2 * n + digit) + c) == a1 * n + c1
                if (a * digit + c) % 2:
                    literal_one &= c1 != 3 * (a * digit + c) // 2
            for digit in (0, 1, 2):
                a1, c1 = 3 * a, a * digit + c
                closure &= 0 < c1 < a1 and c1 % 3 != 0
                coefficient_checks &= all(
                    a * (3 * n + digit) + c == a1 * n + c1 for n in offsets
                )
    check.check('unit representatives are closed under all five restrictions', closure)
    check.check('closure coefficients match literal evaluation', coefficient_checks)
    check.check('the odd restriction detects deletion of the literal one', literal_one)

    a, c = 1, 0
    chain = True
    for k in range(1, 13):
        a, c = binary_restriction(a, c, 1)
        chain &= (a, c) == (3**k, 3**k - 1)
    check.check('all-one representatives retain unbounded multipliers', chain)

    state_origins = state_lifts = state_clocks = True
    state_count = 0
    for e in range(1, 4):
        for c in range(1, 3**e):
            if c % 3 == 0:
                continue
            for k in range(3):
                for endpoint in range(1, 3 ** (e + k)):
                    if endpoint % 3 == 0:
                        continue
                    origin, word = state_word(e, c, k, endpoint)
                    length = len(word)
                    state_origins &= 0 < origin < 2**length and sum(word) == k
                    state_clocks &= length <= 4 * k + 2 * e + 2 * 3 ** (e - 1) - 1
                    for n in offsets:
                        start = 3**e * (2**length * n + origin) + c
                        values, bits = trace(start, length)
                        state_lifts &= (
                            bits == word and values[-1] == 3 ** (e + k) * n + endpoint
                        )
                    state_count += 1
    check.check(
        '4732 lifts from individual unit states have admissible origins',
        state_origins and state_count == 4732,
    )
    check.check(
        'individual-state lifts retain all literal parities and coefficients',
        state_lifts,
    )
    check.check('individual-state clocks obey the proved bound', state_clocks)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    run(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
