"""Check the exact finite inputs to the completion comparison proof.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6016_shifted_completion_comparison/evidence/main.py

Both modes run the full check: nine all-length progression reductions,
the 39-bit gain-aware certificate, actual incoming guards, two first-merge
families, and comparison controls. Uses exact integers/Fraction and tools;
normally seconds, no output files. Finite replays do not prove the general
monotonicity theorem or a universal supplier; the written proof gives the
all-parameter reduction. Exceptions remain active under Python -O.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser
from util.completion import data, endpoint_parameters, progression, require, trajectory


def known_gain_cylinder(checker):
    source, horizon = 1065252552699, 39
    target = trajectory(source, horizon)
    require(target[38].completion - source == F(1355138702437, 282429536481),
            "exact time-38 threshold")
    require(4 < target[38].completion - source < 5, "complete larger-source pool")
    equations = 0
    for offset, time in ((1, 1), (2, 2), (3, 1), (4, 5)):
        side = trajectory(source + offset, time)
        if offset == 4:
            require(side[-1].word == "11111"
                    and side[-1].completion - source == F(1183, 243)
                    and side[-1].completion > target[38].completion,
                    "five-odd-step crossing")
        else:
            require(side[-1].clock < 1, "certified contraction")
        count_equations, exceptions = endpoint_parameters(target[:39], side[:-1], horizon)
        require(not exceptions, "every shorter-head equation excludes")
        equations += count_equations
    checker.check("39-bit earlier comparison: every one of 110 equations excludes",
                  equations == 110)
    word = "1111111111111111111101011000100100"
    length, count, carry = data(word)
    require((length, count, carry) == (34, 25, 850533952163), "shorter word")
    require((source - 27) % 32 == 0, "base source integral")
    require(2**length * target[-1].value - carry == 3**count * ((source - 27) // 32),
            "constant term in the full guard")
    require(target[-1].completion < 32 * source, "known gain dominates source height")
    for parameter in (0, 1, 2, 3, 5, 11, 101, 2295, 589815, 35747463159,
                      200623853741211639, 2**80 + 17):
        original = source + 2**39 * parameter
        smaller = (original - 27) // 32
        left, right = trajectory(original, 39), trajectory(smaller, length)
        require(left[-1].word == target[-1].word and right[-1].word == word,
                "complete words on one fixed integer lift")
        require(left[-1].value == right[-1].value, "common positive endpoint")
        require(right[-1].clock / left[-1].clock == 32, "relative gain")
        require(2**length * left[-1].value - carry == 3**count * smaller,
                "full ternary conductor")
        require(0 < smaller < original, "smaller positive source")
    checker.check("39-bit progression guard and gain 32", True)


def incoming_guard(checker):
    source = 1065252552699
    for parameter in (2, 5, 8, 11, 101):
        original = source + 2**39 * parameter
        candidate = original + 4
        smaller = (2 * candidate - 1) // 3
        require(3 * smaller == 2 * candidate - 1 and 0 < smaller < original,
                "actual smaller incoming odd source")
        for length in (1, 20, 39, 69):
            side = trajectory(candidate, length)[-1]
            _, count, carry = data(side.word)
            require(2**(length + 1) * side.value - 3**count - 2 * carry
                    == 3**(count + 1) * smaller, "entire incoming conductor")
            require(trajectory(smaller, length + 1)[-1].value == side.value,
                    "actual incoming prefix splice")
    checker.check("mixed-conductor exchanges retain every incoming digit", True)


def restricted_cover_control(checker):
    source = 1065252552699
    target = trajectory(source, 39)[-1]
    side = trajectory(source + 4, 39)
    require(all(row.clock >= 1 for row in side), "noncontracting side word")
    require(target.completion - side[-1].shifted
            == F(224850127880192, 1853020188851841), "exact fixed-cover margin")
    for extra, count in ((8, 2), (16, 4), (24, 8), (40, 12)):
        binary, ternary = 2**extra, 3**count
        first = (-(side[-1].value + 1) * pow(3**32, -1, binary)) % binary
        second = ((3 - source) * pow(2**39, -1, ternary)) % ternary
        parameter = first + binary * ((second - first) * pow(binary, -1, ternary) % ternary)
        original = source + 2**39 * parameter
        left = trajectory(original, 39)[-1]
        right = trajectory(original + 4, 39 + extra)
        require(original % ternary == 3 and (original + 4) % ternary == 7,
                "bounded incoming conductor class")
        require(right[-1].word[39:] == "1" * extra, "actual CRT side extension")
        require(all(row.clock >= 1 and row.completion < left.completion
                    and row.shifted < left.shifted for row in right),
                "restricted forward cover fails at each exact source")
        smaller = (original - 27) // 32
        require(trajectory(smaller, 34)[-1].value == left.value
                and left.completion < 32 * original,
                "known gain still settles this fixed-cover example")
    checker.check("fixed-cover CRT failures remain covered by the known gain", True)


def calibrations(checker):
    for source, smaller, length, other_length, stride, other_stride, gain in (
        (795, 447, 12, 8, 4096, 2304, F(16, 9)),
        (155, 111, 11, 1, 2048, 1458, F(1024, 729)),
    ):
        left = trajectory(source, length)
        right = trajectory(smaller, other_length)
        require(left[-1].value == right[-1].value, "calibration common endpoint")
        require(right[-1].clock / left[-1].clock == gain, "clock not completion factor")
        equation_count = 0
        for a in left:
            for b in right:
                if (a.time, b.time) == (length, other_length):
                    continue
                slope = a.clock * stride - b.clock * other_stride
                if slope == 0:
                    require(a.value != b.value, "no earlier identical paths")
                    continue
                parameter = F(b.value - a.value) / slope
                equation_count += 1
                require(parameter < 0 or parameter.denominator != 1,
                        "no earlier meeting of these two fixed paths")
        _, count, carry = data(right[-1].word)
        for parameter in (0, 1, 2, 3, 6, 17, 1000):
            n, y = source + stride * parameter, smaller + other_stride * parameter
            a, b = trajectory(n, length)[-1], trajectory(y, other_length)[-1]
            require(a.word == left[-1].word and b.word == right[-1].word,
                    "lifted calibration words")
            require(a.value == b.value and 0 < y < n, "actual smaller-source join")
            require(2**other_length * a.value - carry == 3**count * y,
                    "complete calibration guard")
        if source == 795:
            require(equation_count == 116 and carry == 2123, "795 family equations")
            require(left[-1].clock > F(3, 2)**3, "at least four odds needed for a gain")
        checker.check(f"first meeting of the two displayed family paths from {source}", True)
    require(trajectory(103, 1)[-1].value == 155, "155 already has an incoming gain")


def controls(checker):
    for multiplier in (3, 5):
        maximum_shift = F(1, multiplier - 2)
        for source in range(1, 66):
            rows = trajectory(source, 12, multiplier)
            for old, new in zip(rows, rows[1:]):
                for shift in (F(0), maximum_shift / 2, maximum_shift):
                    difference = (F(new.value) + shift) / new.clock
                    difference -= (F(old.value) + shift) / old.clock
                    expected = ((1 - (multiplier - 2) * shift) / (multiplier * old.clock)
                                if old.value & 1 else shift / old.clock)
                    require(difference == expected >= 0, "exact shifted increment")
    checker.check("monotone comparisons also admit the plus-five control", True)
    minus = trajectory(5, 30, sign=-1)
    require(all(minus[3 * j].value == 5 and minus[3 * j].clock == F(9, 8)**j
                for j in range(11)), "minus expanding cycle")
    checker.check("minus cycle prevents a finite maximum inverse clock", True)


def main():
    evidence_parser("Exact completion comparison certificates; full in both modes.").parse_args()
    checker = Checker()
    for source, through, horizon in (
        (27, 58, 58), (31, 55, 55), (19567, 42, 42), (183067, 91, 91),
        (1065252552699, 39, 69), (311291, 66, 66), (311295, 66, 66),
        (1827397567, 432, 432), (16199998659579, 44, 61),
    ):
        events, equations = progression(source, through, horizon)
        if source == 1065252552699:
            require(equations == 2673, "all 69-bit equations")
        if source == 16199998659579:
            require(equations == 2561, "all 61-bit equations")
            require(next(row for row in events if row[0] == 4)[1:3]
                    == (61, F(4052555153018976267, 2305843009213693952)),
                    "completion crossing before coefficient contraction")
        checker.check(f"all-length certificate on {source} + 2^{horizon} j", True)
    known_gain_cylinder(checker)
    incoming_guard(checker)
    restricted_cover_control(checker)
    calibrations(checker)
    controls(checker)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
