"""Finite physical-renewal controls; default and --quick agree.

Run from the repository root with uv run --no-sync python and this path.
Exact stdlib arithmetic and tools; no files written; expected seconds.
Domains: 17 positive 11010 events and 119 actual phase pairs; five
first-exit family members; seven listed Farey pairs with both signs;
and actual bridges from two fixed positive events. No divergent orbit,
event recurrence, full window minimum, or external theorem is verified.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def carry(word: tuple[int, ...]) -> int:
    """Compute the affine carry without choosing parity branches."""
    result = 0
    for i, bit in enumerate(word):
        result = 3**bit * result + bit * (1 << i)
    return result


def mechanical(length: int, weight: int) -> tuple[int, ...]:
    """Expand the lower exponent word in the fixed convention."""
    bits: list[int] = []
    for i in range(1, weight + 1):
        exponent = i * length // weight - (i - 1) * length // weight
        bits.extend([1] + [0] * (exponent - 1))
    return tuple(bits)


def orbit(seed: int, steps: int) -> list[int]:
    """Retain the literal positive shortcut orbit through the endpoint."""
    values = [seed]
    for _ in range(steps):
        x = values[-1]
        values.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return values


def valuation(value: int, prime: int) -> int:
    """Compute a finite valuation, refusing the undefined zero case."""
    if value == 0:
        raise ValueError('zero has no finite valuation')
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def check_phases(checks: Checker) -> None:
    """Check actual first mismatch and phase/multiplicity transformations."""
    word = (1, 1, 0, 1, 0)
    length, cp, delta = 5, 23, 5
    events = pairs = 0
    mismatch = transport = budgets = True
    for repetitions in range(2, 9):
        for lift in range(1, 13):
            numerator = cp + (1 << (repetitions * length)) * lift
            if numerator % delta:
                continue
            seed = numerator // delta
            agreement = repetitions * length + valuation(lift, 2)
            values = orbit(seed, agreement + 2 * length + 1)
            bits = tuple(x % 2 for x in values[:-1])
            mismatch &= all(bits[i] == word[i % length] for i in range(agreement))
            mismatch &= bits[agreement] != word[agreement % length]
            events += 1
            for offset in range(length):
                rotated = word[offset:] + word[:offset]
                shifted_carry = carry(rotated)
                odd_count = sum(word[:offset])
                transport &= (1 << offset) * shifted_carry == (
                    3**odd_count * cp + delta * carry(word[:offset])
                )
                for copies in (repetitions, repetitions - 1):
                    if bits[offset : offset + copies * length] != rotated * copies:
                        continue
                    numerator = delta * values[offset] - shifted_carry
                    new_lift, remainder = divmod(numerator, 1 << (copies * length))
                    exponent = (repetitions - copies) * length - offset
                    predicted = Fraction(lift * 3**odd_count) * Fraction(2) ** exponent
                    transport &= remainder == 0 and new_lift == predicted
                    budgets &= valuation(new_lift, 2) - valuation(lift, 2) == exponent
                    budgets &= valuation(new_lift, 3) - valuation(lift, 3) == odd_count
                    old_address = (repetitions - 1) * length + 1
                    new_address = (copies - 1) * length + 1 + offset
                    budgets &= new_address - old_address == -exponent
                    pairs += 1
    checks.check(
        'declared 17 events and 119 realized phase pairs', (events, pairs) == (17, 119)
    )
    checks.check('literal first disagreement at rA plus v2 of the lift', mismatch)
    checks.check('rotated carry and actual signed-lift identity', transport)
    checks.check('two-prime valuation changes and unreduced address change', budgets)
    seed = 6710891
    shifted = (3 * seed + 1) // 2
    checks.check(
        'named truncation and one-step phase controls',
        (delta * seed - cp) // (1 << 10) == 32768
        and (delta * shifted - carry(word[1:] + word[:1])) // (1 << 20) == 48,
    )


def check_exit_surgery(checks: Checker) -> None:
    """Test the actual changed-conductor recipe and its failure modes."""
    word = (1, 1, 0, 1, 0)
    actual = coding = lifts = True
    for repetitions in (1, 5, 9, 13, 17):
        seed = (23 + 32**repetitions) // 5
        length, weight = 5 * repetitions + 1, 3 * repetitions
        values = orbit(seed, length)
        bits = tuple(x % 2 for x in values[:-1])
        candidate = word * repetitions + (0,)
        actual &= bits == candidate
        actual &= values[-2] == (23 + 27**repetitions) // 5
        expected = (23 + 2 * 32**repetitions - 27**repetitions) // 10
        lifts &= seed - values[-1] == expected
        canonical = mechanical(length, weight)
        coding &= all(candidate != canonical[j:] + canonical[:j] for j in range(length))
        coding &= candidate[-2:] == (0, 0) and length <= 2 * weight
    values = orbit(6710891, 52)
    candidate = word * 5 + (0,)
    checks.check(
        'five actual first-exit words and exact growing return formula',
        actual and lifts,
    )
    checks.check('first-exit words fail every cyclic mechanical phase', coding)
    checks.check(
        'named exit surgery has large lift and fails actual square occurrence',
        6710891 - values[26] == 5275998
        and tuple(x % 2 for x in values[26:52]) != candidate,
    )


def quotient_shape(
    length: int, weight: int, parent: int, beta: int, end: int
) -> tuple[int, int, int]:
    """Return N, R and the integer expression under examination at [0,end]."""
    delta = (1 << length) - 3**weight
    halo = max(0, end - length)
    precision = weight - beta
    numerator_bound = (1 << halo) * abs(parent) * 3**precision + (1 << (length + halo))
    exponent_bound = max(halo, abs(end - halo))
    scale = max(12, 1 + (exponent_bound + 1).bit_length())
    power = (precision - 1) // (72 * scale**2)
    value = (
        1
        if power < 2
        else ((1 << power) * abs(delta) + numerator_bound - 1) // numerator_bound
    )
    return numerator_bound, power, value


def check_reanchoring(checks: Checker) -> None:
    """Test exact signs, three-shifts and the two exponential height costs."""
    parents = (
        ((1, 1), (2, 1)),
        ((3, 2), (2, 1)),
        ((3, 2), (5, 3)),
        ((11, 7), (8, 5)),
        ((19, 12), (8, 5)),
        ((19, 12), (27, 17)),
        ((569, 359), (485, 306)),
    )
    wronskians = anchors = shifts = costs = True
    nonunit = 0
    for (au, ku), (av, kv) in parents:
        length, weight = au + av, ku + kv
        du, dv = (1 << au) - 3**ku, (1 << av) - 3**kv
        delta = (1 << length) - 3**weight
        modulus = abs(delta)
        cu, cv = carry(mechanical(au, ku)), carry(mechanical(av, kv))
        cp = carry(mechanical(length, weight))
        wronskians &= au * kv - av * ku == -1 and du < 0 < dv
        wronskians &= cu * dv - cv * du == (1 << (av - 1)) * 3 ** (ku - 1)
        wronskians &= cu * delta - cp * du == (1 << (length - 1)) * 3 ** (ku - 1)
        if modulus == 1:
            continue
        nonunit += 1
        beta = ku - 1
        for sign in (-1, 1):
            left = sign * pow(3, beta, modulus) * pow(du, -1, modulus) % modulus
            right = -sign * pow(3, weight - 1, modulus) * pow(dv, -1, modulus) % modulus
            anchors &= right == left * pow(2, au, modulus) % modulus
            for repetitions in (1, 2, 3, 5, 17):
                address = (repetitions - 1) * length + 1
                z = left * pow(2, -address, modulus) % modulus
                anchors &= z == right * pow(2, -(address + au), modulus) % modulus
                anchors &= (0 < address < length + 2) == (repetitions <= 2)
                if repetitions < 3:
                    continue
                shifted_beta = beta - (repetitions - 2) * weight
                shifted = sign * pow(3, shifted_beta, modulus) * pow(du, -1, modulus)
                shifts &= shifted_beta < 0
                shifts &= z == shifted * pow(2, -(length + 1), modulus) % modulus
        for repetitions in (3, 5, 17):
            copies = repetitions - 2
            shifted_beta = beta - copies * weight
            n_short, _, floor_short = quotient_shape(
                length, weight, du, shifted_beta, length + 2
            )
            n_long, _, floor_long = quotient_shape(
                length, weight, du, beta, (repetitions - 1) * length + 1
            )
            costs &= 1440 * au**14 * n_short > modulus * 3 ** (copies * weight + 1)
            costs &= 5760 * au**14 * n_long > modulus * 3 * (1 << (copies * length + 1))
            costs &= floor_short == floor_long == 1
    checks.check(
        'closed Wronskian at seven exact Farey brackets', wronskians and nonunit == 6
    )
    checks.check(
        'both signed parents have identical representatives and translated windows',
        anchors,
    )
    checks.check(
        'reanchoring preserves the residue and requires the negative three-shift',
        shifts,
    )
    checks.check('both quotient-height losses at all declared nonunit pairs', costs)


def check_bridges(checks: Checker) -> None:
    """Retain actual separator carries on both old conductor signs."""
    good = nonempty = True
    count = 0
    for seed, word, repetitions in (
        (6710891, (1, 1, 0, 1, 0), 5),
        (507, (1, 1, 0), 3),
    ):
        length, weight = len(word), sum(word)
        cp = carry(word)
        delta = (1 << length) - 3**weight
        old_end = repetitions * length
        values = orbit(seed, old_end + 9 + 26)
        bits = tuple(x % 2 for x in values[:-1])
        good &= bits[:old_end] == word * repetitions
        lift, remainder = divmod(delta * seed - cp, 1 << old_end)
        good &= remainder == 0 and lift != 0
        for halo in (0, 1, 3, 9):
            separator = bits[old_end : old_end + halo]
            odd_count, ca = sum(separator), carry(separator)
            for period in (1, 2, 5, 8, 13):
                start = old_end + halo
                new_word = bits[start : start + period]
                cn = carry(new_word)
                new_delta = (1 << period) - 3 ** sum(new_word)
                for copies in (1, 2):
                    if bits[start : start + copies * period] != new_word * copies:
                        continue
                    new_lift, remainder = divmod(
                        new_delta * values[start] - cn, 1 << (copies * period)
                    )
                    defect = (
                        new_delta * 3**odd_count * cp
                        + delta * new_delta * ca
                        - delta * (1 << halo) * cn
                    )
                    good &= remainder == 0
                    good &= (
                        delta * (1 << (halo + copies * period)) * new_lift
                        == new_delta * 3 ** (repetitions * weight + odd_count) * lift
                        + defect
                    )
                    if ca:
                        nonempty &= defect != defect - delta * new_delta * ca
                    count += 1
    checks.check(
        'actual bridge identity retains every separator carry',
        good and nonempty and count >= 40,
    )


def main() -> int:
    """Run every finite control and return the aggregate failure status."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    check_phases(checks)
    check_exit_surgery(checks)
    check_reanchoring(checks)
    check_bridges(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
