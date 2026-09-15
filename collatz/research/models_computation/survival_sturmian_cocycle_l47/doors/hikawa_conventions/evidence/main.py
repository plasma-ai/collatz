#!/usr/bin/env python3
"""Exact finite checks for the Hikawa/L47 dictionary and crossing transform.

Run from the repository root with uv run --no-sync python <this path>.
Default: all words through length 14, rotation witnesses through length 12,
and the joint counting array through length 320. Expected runtime: seconds.
--quick reduces these bounds to 10, 9, and 80 respectively.

Checks literal strict survival against the joint DP, the complete append-1
crossing bijection where its image fits in the enumeration, first-crossing
length/weight and boundary identities, and the finite crossing-tail identity.
Also checks the two-good-rotation counterexample and the binomial bounds on
the finite array. These finite checks do not prove asymptotics or certify a
source version. The universal arguments are on the accompanying research page.
No downloads, floating point, cached outputs, or bare asserts are used.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def survives(word):
    """Literal L47 predicate, including the endpoint; empty word is allowed."""
    threes = 1
    for length, bit in enumerate(word, 1):
        threes *= 3 if bit else 1
        if threes <= 1 << length:
            return False
    return True


def first_crossing(word):
    """Source J convention: begins with 1; only its last prefix fails."""
    return (bool(word) and word[0] == 1 and survives(word[:-1])
            and not survives(word))


def crossing_length(weight):
    """ceil(weight * log_2(3)), exactly, for positive integer weight."""
    return (3 ** weight).bit_length()


def joint_dp(max_length):
    """C(k,d) directly in length/weight coordinates, from the empty prefix."""
    rows = [{0: 1}]
    for length in range(1, max_length + 1):
        row = {}
        for weight, count in rows[-1].items():
            for bit in (0, 1):
                new_weight = weight + bit
                if 3 ** new_weight > 1 << length:
                    row[new_weight] = row.get(new_weight, 0) + count
        rows.append(row)
    return rows


def mapped_crossing(word):
    """Append 1, then enough zeros to make the first crossing."""
    target_length = crossing_length(sum(word) + 1)
    return word + (1,) + (0,) * (target_length - len(word) - 1)


def rotated_after_minimum(word):
    """Compare 3^a/2^j instead of the irrational heights a-beta*j."""
    ratios = [Fraction(1)]
    threes = 1
    for length, bit in enumerate(word, 1):
        threes *= 3 if bit else 1
        ratios.append(Fraction(threes, 1 << length))
    minimum = min(range(len(ratios)), key=ratios.__getitem__)
    return word[minimum:] + word[:minimum], ratios, minimum


def main():
    args = evidence_parser(__doc__).parse_args()
    enum_length = 10 if args.quick else 14
    rotation_length = 9 if args.quick else 12
    max_length = 80 if args.quick else 320
    checker = Checker()
    rows = joint_dp(max_length)
    counts = [sum(row.values()) for row in rows]

    brute_survivors = {}
    brute_crossings = {}
    for length in range(1, enum_length + 1):
        survivors = set()
        crossings = set()
        for word in product((0, 1), repeat=length):
            if survives(word):
                survivors.add(word)
            if first_crossing(word):
                crossings.add(word)
        brute_survivors[length] = survivors
        brute_crossings[length] = crossings
    checker.check(
        f'literal enumeration agrees with every C(k,d), k <= {enum_length}',
        all(dict(Counter(map(sum, words))) == rows[length]
            for length, words in brute_survivors.items()))
    checker.check('boundary seed and small exact length counts',
                  rows[1] == {1: 1}
                  and counts[:11] == [1, 1, 1, 2, 3, 4, 8, 13, 19, 38, 64])

    word = (1, 1, 1, 0)
    rotations = {word[i:] + word[:i] for i in range(len(word))}
    good_rotations = {rotation for rotation in rotations if survives(rotation)}
    checker.check('1110 has exactly two distinct good rotations: 1110, 1101',
                  good_rotations == {(1, 1, 1, 0), (1, 1, 0, 1)})
    checker.check('periodic words require distinguishing rotations from marks',
                  sum(survives((1, 1, 1, 1)[i:] + (1, 1, 1, 1)[:i])
                      for i in range(4)) == 4)
    rotation_ok = True
    for length in range(1, rotation_length + 1):
        for word in product((0, 1), repeat=length):
            if 3 ** sum(word) <= 1 << length:
                continue
            rotated, ratios, minimum = rotated_after_minimum(word)
            rotation_ok &= (len(set(ratios)) == length + 1
                            and minimum < length and survives(rotated))
    checker.check(
        f'positive endpoint gives a good minimum rotation, k <= {rotation_length}',
        rotation_ok)

    max_bijection_weight = max(
        d for d in range(1, enum_length)
        if crossing_length(d + 1) <= enum_length)
    bijection_ok = True
    for weight in range(1, max_bijection_weight + 1):
        domain = {word for words in brute_survivors.values() for word in words
                  if sum(word) == weight}
        images = [mapped_crossing(word) for word in domain]
        target = {word for words in brute_crossings.values() for word in words
                  if sum(word) == weight + 1}
        bijection_ok &= (len(images) == len(set(images))
                         and set(images) == target)
    checker.check(
        f'complete set-level crossing bijection, 1 <= d <= {max_bijection_weight}',
        bijection_ok)
    checker.check('every enumerated first crossing ends in 0 at ceil(lambda*d)',
                  all(word[-1] == 0 and length == crossing_length(sum(word))
                      for length, words in brute_crossings.items() for word in words))

    max_weight = max(d for d in range(1, max_length)
                     if crossing_length(d + 1) <= max_length)
    weights = {d: sum(rows[k].get(d, 0) for k in range(d, crossing_length(d)))
               for d in range(1, max_weight + 1)}
    crossings = {d: rows[crossing_length(d) - 1].get(d, 0)
                 for d in range(1, max_weight + 2)}
    checker.check('the excluded empty word leaves X(1)=1; W_weight(0)=0',
                  crossings[1] == 1
                  and not any(row.get(0, 0) for row in rows[1:]))
    checker.check(f'weight totals equal next boundary counts, d <= {max_weight}',
                  all(weights[d] == crossings[d + 1] for d in weights))
    checker.check(f'weight totals are nondecreasing, d <= {max_weight}',
                  all(weights[d] <= weights[d + 1]
                      for d in range(1, max_weight)))
    checker.check('small exact weight totals',
                  [weights[d] for d in (1, 2, 3, 4, 5, 10)]
                  == [1, 2, 3, 7, 12, 961])
    checker.check('changing the index is not an exact marginal identity',
                  weights[4] == 7 and counts[crossing_length(4) - 1] == 8)

    crossing_times = {crossing_length(d): crossings[d] for d in crossings}
    checker.check('per-step loss equals the unique first-crossing weight',
                  all(2 * counts[k - 1] - counts[k]
                      == crossing_times.get(k, 0)
                      for k in range(2, crossing_length(max_weight + 1) + 1)))
    checker.check('noncrossing steps double exactly',
                  all(counts[k] == 2 * counts[k - 1]
                      for k in range(2, crossing_length(max_weight + 1) + 1)
                      if k not in crossing_times))

    end = crossing_length(max_weight + 1)
    tail = counts[end]
    tail_ok = True
    for k in range(end - 1, 0, -1):
        tail += crossing_times.get(k + 1, 0) << (end - k - 1)
        tail_ok &= counts[k] << (end - k) == tail
    checker.check(f'exact finite crossing-tail identity for every 1 <= k < {end}',
                  tail_ok)
    checker.check('cycle lower and first-bit upper bounds for all admissible cells',
                  all(k * row.get(d, 0) >= comb(k, d)
                      and row.get(d, 0) <= comb(k - 1, d - 1)
                      for k, row in enumerate(rows[1:], 1)
                      for d in range(1, k + 1) if 3 ** d > 1 << k))

    block_ok = True
    for d in range(10, max_weight + 2):
        end = crossing_length(d)
        for width in (1, 2, 7, 12):
            if end - width < 2:
                continue
            loss = (counts[end - width] << width) - counts[end]
            actual = sum(count << (end - time)
                         for time, count in crossing_times.items()
                         if end - width < time <= end)
            block_ok &= (loss == actual
                         and loss <= ((1 << width) - 1) * crossings[d])
    checker.check('bounded-block loss identity and monotone-crossing bound', block_ok)
    print(f'Coverage: words k <= {enum_length}; rotations k <= {rotation_length}; '
          f'joint DP k <= {max_length}; complete weight totals d <= {max_weight}.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
