"""Closed-cycle controls for regrouping one expanding core; exact arithmetic."""

import json
import math
from fractions import Fraction

from util.checks import require, save
from util.first_tests import affine, controls, primitive_cycle


def rational_step(x, q=1, base=3):
    require(x.denominator % 2, "x.denominator % 2")
    bit = x.numerator % 2
    return (base * x + q) / 2 if bit else x / 2


def fixed_cycle(word, q=1, base=3):
    a, b, c = affine(word, base)
    require(b > a, "b > a")
    x = Fraction(q * c, b - a)
    rows = []
    y = x
    for bit in word:
        require(y > 0 and y.denominator % 2 == 1, "y > 0 and y.denominator % 2 == 1")
        require(y.numerator % 2 == bit, "y.numerator % 2 == bit")
        rows.append(y)
        y = rational_step(y, q, base)
    require(y == x, "y == x")
    return rows


def compositions(n, parts):
    if parts == 1:
        yield (n,)
        return
    for head in range(n + 1):
        for rest in compositions(n - head, parts - 1):
            yield ((head,) + rest)


def check_source(word, q=1, base=3):
    require(word[-1] == 0, "word[-1] == 0")
    core = word[:-1]
    a, b, c = affine(core, base)
    require(b < a < 2 * b and c > 0, "b < a < 2 * b and c > 0")
    source = fixed_cycle(word, q, base)
    x, maximum = (source[0], max(source))
    require(x == Fraction(q * c, 2 * b - a), "x == Fraction(q * c, 2 * b - a)")
    example = fixed_cycle(core * 2 + [0, 0], q, base)
    target = x * Fraction(a + b, a + 2 * b)
    require(example[0] == target, "example[0] == target")
    require(max(example) > maximum, "max(example) > maximum")
    if x.denominator == 1:
        require(
            (target.denominator == 1) == (x.numerator % (a + 2 * b) == 0),
            "(target.denominator == 1) == (x.numerator % (a + 2 * b) == 0)",
        )
    count = 0
    for repetitions in range(2, 6):
        for gaps in compositions(repetitions, repetitions):
            output_word = []
            for gap in gaps:
                output_word.extend(core)
                output_word.extend([0] * gap)
            output = fixed_cycle(output_word, q, base)
            if set(gaps) == {1}:
                require(max(output) == maximum, "max(output) == maximum")
            else:
                require(max(output) > maximum, "max(output) > maximum")
            count += 1
    return {
        "q": q,
        "base": base,
        "word": "".join(map(str, word)),
        "source": str(x),
        "source_maximum": str(maximum),
        "doubled_source": str(target),
        "doubled_maximum": str(max(example)),
        "guard_modulus": a + 2 * b,
        "schedules": count,
    }


def main():
    result = []
    for row in controls():
        if len(row["records"]) == 1:
            word, _ = primitive_cycle(row["m"], row["q"])
            result.append(check_source(word, row["q"]))
    result.append(check_source([1, 0]))
    result.append(check_source([1, 1, 0, 0]))
    result.append(check_source([1, 1, 1, 0, 0]))
    for start in (13, 17):
        x = Fraction(start)
        word = []
        for _ in range(100):
            word.append(x.numerator % 2)
            x = rational_step(x, 1, 5)
            if x == start:
                break
        else:
            raise AssertionError("5x+1 control did not return")
        for phase in range(len(word)):
            w = word[phase:] + word[:phase]
            a, b, _ = affine(w[:-1], 5)
            if w[-1] == 0 and b < a < 2 * b:
                result.append(check_source(w, 1, 5))
                break
        else:
            raise AssertionError("no suitable phase in 5x+1 control")
    save("closed_core_test.json", json.dumps(result, indent=2) + "\n")
    core = [1, 1, 1, 0]
    source = fixed_cycle(core * 2 + [0, 0], 295)
    target = fixed_cycle(core + [0], 295)
    require(
        source[0] == 817 and target[0] == 1121, "source[0] == 817 and target[0] == 1121"
    )
    require(
        all((x.denominator == 1 for x in source + target)),
        "all((x.denominator == 1 for x in source + target))",
    )
    require(
        max(source) == 6536 and max(target) == 4484,
        "max(source) == 6536 and max(target) == 4484",
    )
    a, b, _ = affine(core)
    require(
        math.gcd(a + b, (2 * b - a) * (2 * b + a)) == 1,
        "math.gcd(a + b, (2 * b - a) * (2 * b + a)) == 1",
    )
    core5 = [1, 0]
    source5 = fixed_cycle(core5 * 2 + [0, 0], 13, 5)
    target5 = fixed_cycle(core5 + [0], 13, 5)
    require(
        source5[0] == 3 and target5[0] == Fraction(13, 3),
        "source5[0] == 3 and target5[0] == Fraction(13, 3)",
    )
    require(
        all((x.denominator == 1 for x in source5)),
        "all((x.denominator == 1 for x in source5))",
    )
    for start in (5, 17):
        x = Fraction(start)
        word = []
        for _ in range(100):
            word.append(x.numerator % 2)
            x = rational_step(x, -1, 3)
            if x == start:
                break
        else:
            raise AssertionError("minus-one native control did not return")
        a, b, c = affine(word)
        require(a > b and start * (b - a) == -c, "a > b and start * (b - a) == -c")
