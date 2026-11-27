"""Constant fibers, exact long-word witnesses and reserve-overflow cuts."""

from fractions import Fraction

from .model import (
    affine, canonical, coordinates, edge_word, endpoint, fiber, literal,
    need, parent, valuation,
)

LONG_W = "EOEEEOEOOOEEEEOEEEOOEOEEEEEO"
LONG_V = "EOEOOEOEEEOOEEEOEOEEOOEEOOEE"
LONG_CONSTANT = 422849469
GUARD_RESIDUE = 8680203
RETURN_ROWS = (
    (2, 1, "1/2", "1/2"),
    (4, 3, "1/8", "5/8"),
    (6, 4, "3/32", "31/32"),
    (10, 5, "9/128", "157/128"),
    (12, 7, "81/2048", "2437/2048"),
    (15, 9, "81/8192", "6533/8192"),
    (17, 11, "243/65536", "52367/65536"),
    (20, 12, "729/262144", "288173/262144"),
    (22, 13, "6561/2097152", "3642133/2097152"),
    (24, 15, "6561/8388608", "7836437/8388608"),
    (26, 17, "2187/16777216", "8204551/16777216"),
    (28, 18, "19683/134217728", "140949823/134217728"),
)


def constant_fibers():
    # Forward enumeration and backward recurrence are distinct implementations.
    table = {0: {0: ""}}
    comparisons = 0
    for length in range(1, 14):
        next_table = {}
        for words in table.values():
            for word in words.values():
                for letter in "EO":
                    extended = word+letter
                    odd, constant = affine(extended)
                    by_count = next_table.setdefault(constant, {})
                    need(odd not in by_count, "forward constant/length/count uniqueness")
                    by_count[odd] = extended
        for constant, words in next_table.items():
            need(fiber(constant, length) == words,
                 "backward fibers equal exhaustive forward enumeration",
                 (length, constant))
            comparisons += 1
        table = next_table
    need(comparisons == 7769, "all declared small constant fibers compared")

    masks = {0: 1}
    expected_counts = [2, 3, 5, 9, 17, 33, 65, 128, 252, 497, 981,
                       1939, 3838, 7603, 15074, 29904, 59346, 117815]
    expected_holes = [0]*13+[2, 9, 30, 96, 281]
    first_holes = {}
    for length in range(1, 19):
        next_masks = {}
        for constant, mask in masks.items():
            even_constant = constant+2**(length-1)
            next_masks[even_constant] = next_masks.get(even_constant, 0) | mask
            next_masks[3*constant] = next_masks.get(3*constant, 0) | (mask << 1)
        masks = next_masks
        holes = {}
        for constant, mask in masks.items():
            low = (mask & -mask).bit_length()-1
            high = mask.bit_length()-1
            if mask != (1 << (high+1))-(1 << low):
                holes[constant] = [odd for odd in range(length+1) if mask >> odd & 1]
        need(len(masks) == expected_counts[length-1]
             and len(holes) == expected_holes[length-1],
             "declared exhaustive constant-support census", length)
        if length == 14:
            first_holes = holes
    need(first_holes == {24573: [1, 2, 5, 6], 24609: [3, 4, 7, 8]},
         "exact earliest noninterval fibers")
    need(sorted(fiber(LONG_CONSTANT, 28)) == [9, 10, 11, 12],
         "long-word fiber retains every odd count")
    return "7769 backward/forward comparisons through length 13; complete support census through 18"


def first_branch():
    inputs = ((3, 1), (5, 1), (7, 1), (7, 145), (11, 49), (15, 17), (31, 49))
    for exponent, unit in inputs:
        need(exponent >= 3 and exponent % 2 and unit % 8 == 1 and unit % 3,
             "first-branch input guards")
        rank, shifted = 2**exponent*unit, 3**exponent*unit
        height = valuation(3**(exponent-1)*unit-1, 2)-1
        last = (height-1)//2
        values = []
        for index in range(last+1):
            value = 2+Fraction(3**index*(shifted-3), 2**(2*index+1))
            need(value.denominator == 1, "F-block formula is integral")
            value = int(value)
            need(parent(rank if index == 0 else values[-1])[:2] == (value, 1),
                 "F-block is the actual ancestor path")
            need(valuation(16*value-5, 3) == (index+1 if index < 2 else 3),
                 "short twin side-branch valuation obstruction")
            values.append(value)
        if height % 2:
            need(coordinates(values[-1])[0] >= 2, "odd-height F-block exits valuation one")
        else:
            output = 1+Fraction(3**last*(shifted-3), 2**(2*last+3))
            need(output.denominator == 1, "first G-output is integral")
            output = int(output)
            need(values[-1] % 8 == 6 and output % 3 == 1
                 and parent(values[-1])[:2] == (output, 2),
                 "first actual G branch with no ternary cancellation")
            need(valuation(16*output-7, 3) == (1 if last == 0 else 2),
                 "first G-output short noncanonical guard obstruction")
    need(parent(18560)[:2] == (158558, 1)
         and parent(158558)[:2] == (39640, 2) and 39640//2 > 18560,
         "later local half reduction does not pay unchanged original")
    return "seven exact F/G excursion inputs, including the 18560 original-threshold fixture"


def long_word_family():
    need(affine(LONG_W) == (10, LONG_CONSTANT)
         and affine(LONG_V) == (12, LONG_CONSTANT)
         and len(LONG_W) == len(LONG_V) == 28,
         "exact nonlocal word collision")
    need(LONG_W.count("E") == 18 and LONG_V.count("E") == 16,
         "long-word even budgets")
    rank, word = 100352, ""
    for length, budget, alpha, beta in RETURN_ROWS:
        rank, _, edge = edge_word(rank)
        word += edge
        need(word == LONG_W[:length] and word.count("E") == budget,
             "specified complete parent-return cut")
        odd, constant = affine(word)
        ternary = valuation(constant, 3)
        factor = Fraction(2, 3)**ternary
        need(Fraction(3**odd, 2**length)*factor == Fraction(alpha)
             and Fraction(constant, 2**length)*factor == Fraction(beta),
             "exact actual-ancestor affine coefficients")
        need(Fraction(alpha)*GUARD_RESIDUE+Fraction(beta) == rank,
             "coefficient table matches base ancestor")
    need(word == LONG_W, "all twelve return rows cover the complete long word")
    need(min(Fraction(row[2]) for row in RETURN_ROWS) == Fraction(3**7, 2**24)
         and all(Fraction(row[3]) > 0 for row in RETURN_ROWS)
         and 3**30 > 2**47,
         "exact arithmetic supporting the uniform i>=23 inequality")

    inputs = ((25, 1), (25, 4), (31, 8), (101, 2),
              (23, 1), (23, 3), (27, 5), (103, 1))
    for exponent, precision in inputs:
        modulus2, modulus3 = 2**29, 3**(2*precision)
        unit2 = GUARD_RESIDUE*pow(3**exponent, -1, modulus2) % modulus2
        unit3 = pow(2**(exponent-1), -1, modulus3)
        unit = unit2+modulus2*((unit3-unit2)*pow(modulus2, -1, modulus3) % modulus3)
        rank, payer = 2**exponent*unit, 2**(exponent-2)*unit
        shifted = 3**exponent*unit
        need(unit > 0 and unit % 8 == 1 and unit % 3
             and rank % modulus3 == 2 and shifted % modulus2 == GUARD_RESIDUE,
             "long-word CRT source is one native positive integer")
        first = "O"*exponent+LONG_W
        second = "O"*(exponent-2)+LONG_V
        end1 = literal(rank-1, first)[-1]
        end2 = literal(payer-1, second)[-1]
        need(end1 == end2 and payer*4 == rank,
             "literal long-word meeting pays unchanged R/4")
        need(first.count("O") == second.count("O") == exponent+10,
             "long-word equal total odd counts")
        ancestor, used = rank, 0
        for length, budget, alpha, beta in RETURN_ROWS:
            ancestor, cost, _ = parent(ancestor)
            used += cost
            need(ancestor == Fraction(alpha)*shifted+Fraction(beta)
                 and used == budget and ancestor > rank,
                 "each actual ancestor exceeds unchanged original")
        need(endpoint(ancestor) == end1 and used == 18,
             "long-word target is exactly the twelfth actual ancestor")
    return "exact 12-row parent table and eight CRT families, i from 23 through 103"


def reverse_cut(end_shift, word):
    value, odd, even = end_shift, 0, 0
    for remaining in range(len(word), 0, -1):
        letter = word[remaining-1]
        if letter == "O":
            if value % 3:
                return value, word[:remaining], odd, even
            value = 2*value//3
            odd += 1
        else:
            value = 2*value-1
            even += 1
        need(value >= 2, "overflow reverse path remains positive integral")
    return value, "", odd, even


def overflow():
    cases = (
        (24573, 2, 5, 14867, 466, 5, 45),
        (24573, 2, 6, 14867, 466, 5, 45),
        (24609, 4, 7, 5495, 688, 3, 9),
        (24609, 4, 8, 5495, 688, 3, 9),
    )
    for constant, original_odd, alternate_odd, unit, expected, remaining_length, remaining_constant in cases:
        options = fiber(constant, 14)
        first, second = options[original_odd], options[alternate_odd]
        exponent, rank = 2, 4*unit
        need(alternate_odd-original_odd > exponent, "overflow actually exceeds reserve")
        end_shift = literal(rank-1, "OO"+first)[-1]+1
        value, prefix, odd, even = reverse_cut(end_shift, second)
        need(prefix.endswith("O") and odd == exponent+original_odd and even == 5,
             "first failed odd inverse occurs at exact reserve exhaustion")
        _, actual_constant = affine(prefix)
        need(value == expected and len(prefix) == remaining_length
             and actual_constant == remaining_constant,
             "overflow exact cut witness")
        need(value == Fraction(unit+actual_constant, 2**len(prefix))
             and actual_constant % 3 == 0 and value % 3 != 0,
             "overflow cut formula and failed divisibility guard")
        need(actual_constant < (2**(exponent+len(prefix))-1)*unit
             and value < rank, "overflow residual inequality pays original")
        tail = second[len(prefix):]
        need(literal(value-1, tail)[-1]+1 == end_shift, "overflow literal suffix meeting")
        head = value-1
        while head % 2 == 0:
            head //= 2
        need(canonical(head+1) < rank, "overflow canonical payer remains below original")

    # Boundary delta=i, where the alternative starts at an even physical head.
    unit = 269399923
    rank = 4*unit
    end_shift = literal(rank-1, "OO"+LONG_W)[-1]+1
    need(literal(unit-1, LONG_V)[-1]+1 == end_shift,
         "exhausted-reserve boundary meeting")
    head, removed = unit-1, 0
    while head % 2 == 0:
        head //= 2
        removed += 1
    need(canonical(head+1) == 134699962 < rank and removed == 1,
         "delta=i boundary canonical payer and removed even cost")
    return "four support-hole overflow cuts and the delta=i even-head boundary"
