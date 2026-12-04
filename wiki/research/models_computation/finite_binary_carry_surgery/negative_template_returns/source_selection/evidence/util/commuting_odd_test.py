"""Exact closed-cycle test of moving one odd step through shared zero runs.

Input and output retain the same offset. Minimal offsets manufacture native
integer controls; they are never treated as original-unit examples.
"""

import itertools
import json
import math

from util.checks import require, save
from util.closed_core_test import fixed_cycle
from util.first_tests import affine
from util.mixed_core_test import first_crossing_word


def check(prefix, j=1, base=3):
    s = 2**j
    left = list(prefix) + [1] + [0] * (2 * j)
    right = list(prefix) + [0] * (2 * j) + [1]
    middle = list(prefix) + [0] * j + [1] + [0] * j
    source_word = left + right + [0] * (2 * j)
    target_word = middle + [0] * j
    a, b, c = affine(left, base)
    ar, br, d = affine(right, base)
    am, bm, e = affine(middle, base)
    require(a == ar == am and b == br == bm, "a == ar == am and b == br == bm")
    require(s * c + d == (s + 1) * e, "s * c + d == (s + 1) * e")
    if a >= s * b:
        return None
    determinant = (s * b - a) * (s * b + a)
    carry = a * c + b * d
    offset = determinant // math.gcd(determinant, carry)
    source = fixed_cycle(source_word, offset, base)
    target = fixed_cycle(target_word, offset, base)
    y = source[0]
    z = source[len(left)]
    x = target[0]
    require(
        all((v.denominator == 1 for v in source)),
        "all((v.denominator == 1 for v in source))",
    )
    require(x == (s * y + z) / (s + 1), "x == (s * y + z) / (s + 1)")
    require(y < x < z, "y < x < z")
    require(max(target) < max(source), "max(target) < max(source)")
    require(
        x.denominator == (s + 1) // math.gcd(s + 1, int(s * y + z)),
        "x.denominator == (s + 1) // math.gcd(s + 1, int(s * y + z))",
    )
    require(
        math.gcd(a + b, s + 1) % x.denominator == 0,
        "math.gcd(a + b, s + 1) % x.denominator == 0",
    )
    if math.gcd(a + b, s + 1) == 1:
        require(
            all((v.denominator == 1 for v in target)),
            "all((v.denominator == 1 for v in target))",
        )
    if j == 1 and base == 3:
        require(math.gcd(a + b, 3) == 1, "math.gcd(a + b, 3) == 1")
        require(
            all((v.denominator == 1 for v in target)),
            "all((v.denominator == 1 for v in target))",
        )
        require(int(y - z) % 3 == 0, "int(y - z) % 3 == 0")
    for i in range(len(prefix) + 1):
        require(
            target[i] == (s * source[i] + source[len(left) + i]) / (s + 1),
            "target[i] == (s * source[i] + source[len(left) + i]) / (s + 1)",
        )
    require(
        target[len(prefix) + j + 1] == s * s * x,
        "target[len(prefix) + j + 1] == s * s * x",
    )
    require(
        source[len(prefix) + 1] == s * s * z, "source[len(prefix) + 1] == s * s * z"
    )
    require(
        source[2 * len(prefix) + 4 * j + 2] == s * s * y,
        "source[2 * len(prefix) + 4 * j + 2] == s * s * y",
    )
    return {
        "prefix": "".join(map(str, prefix)),
        "j": j,
        "base": base,
        "A": a,
        "B": b,
        "C_Q": c,
        "C_R": d,
        "C_S": e,
        "offset": offset,
        "source": str(y),
        "other_source": str(z),
        "target": str(x),
        "source_max": str(max(source)),
        "target_max": str(max(target)),
        "source_word": "".join(map(str, source_word)),
        "target_word": "".join(map(str, target_word)),
        "negative_cores": b < a,
        "source_first_crossing": first_crossing_word(source_word)
        if base == 3
        else None,
        "remaining_divisor": x.denominator,
        "gcd_bound": math.gcd(a + b, s + 1),
    }


def main():
    counts = {}
    examples = []
    guard_failures = []
    for j in range(1, 5):
        tested = 0
        negative = 0
        nonintegral = 0
        first_crossings = 0
        for length in range(0, 13):
            for prefix in itertools.product((0, 1), repeat=length):
                row = check(prefix, j)
                if row is None:
                    continue
                tested += 1
                negative += row["negative_cores"]
                first_crossings += row["source_first_crossing"]
                if row["remaining_divisor"] > 1:
                    nonintegral += 1
                    if not any((r["j"] == j for r in guard_failures)):
                        guard_failures.append(row)
        counts[j] = {
            "tested": tested,
            "negative_cores": negative,
            "first_crossings": first_crossings,
            "nonintegral_targets": nonintegral,
        }
    for prefix in (
        [],
        [1, 1, 1],
        [1, 1, 1, 1, 1, 0],
        list(map(int, "110111110101101110111101001110110111111001111000101010001")),
    ):
        row = check(prefix)
        if row is not None:
            examples.append(row)
    five_control = None
    for length in range(10):
        for prefix in itertools.product((0, 1), repeat=length):
            row = check(prefix, base=5)
            if row is not None and row["remaining_divisor"] > 1:
                five_control = row
                break
        if five_control:
            break
    require(five_control is not None, "five_control is not None")
    output = {
        "counts": counts,
        "examples": examples,
        "long_clock_guard_failures": guard_failures,
        "base_five_failure": five_control,
    }
    save("commuting_odd_test.json", json.dumps(output, indent=2) + "\n")
