"""Exact finite constituents of the price-area counterfamily.

The proof, not this program, excludes the infinite nonresonant exponent
tail and establishes the existence of its large-parameter threshold.
"""

from fractions import Fraction as F
import re

from tools import Checker, evidence_parser

POLE_CONSTANT = 496643313521830940365805488549844284417


def depth(value: int) -> int:
    return (value & -value).bit_length() - 1


def all_energy(value: int, threshold: int) -> int:
    size = threshold + 1
    mask, width = value, 1
    while 2 * width <= size:
        mask &= mask >> width
        width *= 2
    if width < size:
        mask &= mask >> (size - width)
    return mask.bit_count()


def weighted_energy(value: int, threshold: int, ratio: F) -> F:
    lengths = sorted(len(run) for run in bin(value)[2:].split('0') if run)
    result = F(0)
    for length in lengths:
        result = max(0, length - threshold) + ratio * result
    return result


def finite_record_mass(bank: int, cap: int) -> tuple[int, int, int]:
    mass = position_mass = count = 0
    value = bank
    for exponent in range(cap + 1):
        if all_energy(value - 1, 12 + exponent // 100):
            bits = bin(value - 1)[2:]
            for run in re.finditer('1+', bits):
                score = 100 * (run.end() - run.start() - 12) - exponent
                if score > 0:
                    mass += score
                    position_mass += score * (len(bits) - run.end() + 1)
                    count += 1
        value *= 3
    return mass, position_mass, count


def rational_shadow(checker: Checker) -> None:
    denominator = 3**256
    numerator = -denominator - POLE_CONSTANT
    steps = odds = maximum_depth = 0
    finite = True
    integer_entry = 0
    depths: list[int] = []
    while (denominator > 1 or numerator != 1) and steps < 1000:
        y = numerator + denominator
        if y == 0:
            finite = False
            break
        current_depth = depth(abs(y))
        depths.append(current_depth)
        maximum_depth = max(maximum_depth, current_depth)
        if numerator % 2:
            if denominator > 1:
                numerator = (numerator + denominator // 3) // 2
                denominator //= 3
                if denominator == 1:
                    integer_entry = numerator
            else:
                numerator = (3 * numerator + 1) // 2
            odds += 1
        else:
            numerator //= 2
        steps += 1
    checker.check('rational shadow reaches 1 with the stated depths', finite and (
        numerator, denominator, steps, odds, maximum_depth
    ) == (1, 1, 555, 350, 128) and integer_entry == 236756963057428)
    checker.check('third deep anchor and both actual-clearance score bounds', finite
                  and depths[1] == 128
                  and max(3 * value - 2 * time for time, value in enumerate(depths)) == 382
                  and max(3 * value - 2 * time for time, value in enumerate(depths)
                          if time >= 129) == -258)


def integer_family(checker: Checker) -> None:
    modulus = 3**512
    rho = pow(2**129, -1, 3**128)
    target = POLE_CONSTANT + 3**384 * rho
    exponent, order, current_modulus = 0, 2, 3
    lifted = True
    for _ in range(511):
        current_modulus *= 3
        options = [exponent + digit * order for digit in range(3)]
        matches = [value for value in options
                   if pow(2, value, current_modulus) == target % current_modulus]
        if len(matches) != 1:
            lifted = False
            break
        exponent = matches[0]
        order *= 3
    checker.check('integer-family exponent congruence', lifted and exponent % 2 == 0
                  and current_modulus == modulus
                  and pow(2, exponent, modulus) == target % modulus)
    checker.check('positive-tail score coefficient is negative',
                  3**5 < 2**8 and 3 * F(3, 5) + 3 * F(1, 100) * F(8, 5) - 2 < 0)


def pole_profiles(checker: Checker) -> None:
    source_constant = 2**129 * POLE_CONSTANT + 3**384
    checker.check('pole sizes and the third-run congruence', source_constant.bit_length() == 609
                  and POLE_CONSTANT.bit_length() == 129 and POLE_CONSTANT % 3 == 1
                  and depth(3**256 - POLE_CONSTANT) == 129)
    for constant, expected_cutoff in ((source_constant, 30651), (POLE_CONSTANT, 6651)):
        bound = (F(1, 2) * constant.bit_length() + 2) / F(1, 100)
        cutoff = bound.numerator // bound.denominator + 1
        baseline = -constant.bit_length() - 12
        power = 1
        dominates = True
        for exponent in range(cutoff + 1):
            size = (constant * power).bit_length()
            complement = (1 << size) - 1 - constant * power
            fringe_upper = all_energy(power - 1, 12) + all_energy(complement, 12)
            upper_scaled = 100 * (-size - 12) + 50 * fringe_upper - exponent
            dominates &= upper_scaled <= 100 * baseline
            power *= 3
        complement0 = (1 << constant.bit_length()) - 1 - constant
        checker.check(f'complete finite fringe reduction through {expected_cutoff}',
                      cutoff == expected_cutoff and dominates
                      and all_energy(complement0, 12) == 0)
    kappa, high = F(1, 100), F(161, 100)
    source = [F(-492) - 384 * p for p in (kappa, high)]
    target = [F(-141) - 256 * p for p in (kappa, high)]
    increase = (2 * target[0] - target[1]) - (2 * source[0] - source[1])
    checker.check('full price-area increase exceeds the proposed local toll',
                  increase == F(3687, 25) and increase > 14)


def finite_control(checker: Checker) -> None:
    depths = [512 + i // 6 for i in range(20)]
    word: list[int] = []
    anchors: list[int] = []
    for value in depths:
        anchors.append(len(word))
        word.extend([1] * value + [0])
    word.extend([1] * 518 + [0])
    carry = odds = 0
    for time, parity in enumerate(word):
        if parity:
            carry = 3 * carry + (1 << time)
            odds += 1
    modulus = 1 << len(word)
    seed = (-carry * pow(3**odds, -1, modulus)) % modulus
    exits = [time + value for time, value in zip(anchors, depths, strict=True)]
    bank0 = bank1 = 0
    local_banks: dict[int, int] = {}
    x = seed
    observed: list[int] = []
    parities_match = seed > 0
    for time in range(300000):
        observed.append(depth(x + 1))
        if time < len(word):
            parities_match &= x % 2 == word[time]
        if time == exits[0]:
            bank0 = x + 1
        if time == exits[-1]:
            bank1 = x + 1
        if time in (exits[4], exits[5]):
            local_banks[time] = x + 1
        if x == 1:
            break
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    pd_anchors: set[int] = set()
    best = -10**20
    anchor_set = set(anchors)
    for time in range(len(observed) - 1, -1, -1):
        score = 3 * observed[time] - 2 * time
        if time in anchor_set and score >= best:
            pd_anchors.add(time)
        best = max(best, score)
    valid = parities_match and x == 1 and pd_anchors == anchor_set
    checker.check('finite positive control has twenty actual pd anchors', valid)
    if not valid or not bank0 or not bank1:
        return
    total_time = exits[-1] - exits[0]
    cap = sum(depths[1:])
    checker.check('finite matched cutoff and complete interval length',
                  (cap, total_time, len(anchors) - 1) == (9752, 9771, 19))
    power_bank = bank0
    upper_bound = True
    for exponent in range(cap + 1):
        upper_bound &= 100 * all_energy(power_bank - 1, 12) - exponent <= 50000
        power_bank *= 3
    first = weighted_energy(bank0 - 1, 12, F(1, 2))
    last = weighted_energy(bank1 - 1, 12, F(1, 2))
    checker.check('exact finite profiles refute the proposed accumulated drift',
                  upper_bound and first == 500 and last == 506
                  and last - first > -F(3, 100) * total_time + 14 * 19)
    next_bank = (bank0 + 1) >> 513
    before = (3**512 * next_bank << 513) - 1
    after = 3**512 * bank0 - 1
    loss = weighted_energy(before, 12, F(9, 10)) - weighted_energy(after, 12, F(9, 10))
    checker.check('a subtraction price of three fifths is insufficient',
                  before - after == 3**512 and loss == F(74873, 100)
                  and loss > F(3, 5) * 512 + 2)
    checker.check('first finite per-run-mass test retains the position charge',
                  finite_record_mass(bank0, cap) == (9123582, 2513828172, 576)
                  and finite_record_mass(bank1, 0) == (50600, 101200, 1))
    before_mass = finite_record_mass(local_banks[exits[4]], sum(depths[5:]))
    after_mass = finite_record_mass(local_banks[exits[5]], sum(depths[6:]))
    checker.check('both finite run masses can increase on an actual pd interval',
                  before_mass == (9129009, 2496645739, 557)
                  and after_mass == (9163214, 2604985129, 582)
                  and after_mass[0] - before_mass[0] == 34205
                  and after_mass[1] - before_mass[1] == 108339390)


def main() -> int:
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    direct = all(all_energy(z, s) == sum(max(0, len(run) - s)
                 for run in bin(z)[2:].split('0'))
                 for z in range(2048) for s in (0, 8, 12))
    checker.check('all-run upper bound agrees with direct window counting', direct)
    rational_shadow(checker)
    integer_family(checker)
    pole_profiles(checker)
    finite_control(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
