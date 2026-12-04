"""Paired native-word grammar: repeated carry-preserving odd-step moves."""

import itertools
import json
import math
from fractions import Fraction

from util.checks import require, save
from util.closed_core_test import fixed_cycle
from util.first_tests import affine, controls, primitive_cycle


def expand(tokens, j):
    qword, rword, sword = ([], [], [])
    for token in tokens:
        if token in "01":
            for word in (qword, rword, sword):
                word.append(int(token))
        else:
            qword += [1] + [0] * (2 * j)
            rword += [0] * (2 * j) + [1]
            sword += [0] * j + [1] + [0] * j
    return (qword, rword, sword)


def parse(qword, rword, j):
    i = 0
    tokens = []
    while i < len(qword):
        if qword[i] == rword[i]:
            tokens.append(str(qword[i]))
            i += 1
        elif qword[i : i + 2 * j + 1] == [1] + [0] * (2 * j) and rword[
            i : i + 2 * j + 1
        ] == [0] * (2 * j) + [1]:
            tokens.append("t")
            i += 2 * j + 1
        else:
            return None
    return "".join(tokens) if "t" in tokens else None


def check(tokens, j):
    require("t" in tokens, "'t' in tokens")
    s = 2**j
    qword, rword, sword = expand(tokens, j)
    require(parse(qword, rword, j) == tokens, "parse(qword, rword, j) == tokens")
    a, b, c = affine(qword)
    ar, br, d = affine(rword)
    am, bm, e = affine(sword)
    require(a == ar == am and b == br == bm, "a == ar == am and b == br == bm")
    require(
        c < d <= s * s * c and s * c + d == (s + 1) * e,
        "c < d <= s * s * c and s * c + d == (s + 1) * e",
    )
    if not b < a < s * b:
        return None
    determinant = s * s * b * b - a * a
    carry = a * c + b * d
    offset = determinant // math.gcd(determinant, carry)
    source_word = qword + rword + [0] * (2 * j)
    target_word = sword + [0] * j
    source = fixed_cycle(source_word, offset)
    target = fixed_cycle(target_word, offset)
    y, z, x = (source[0], source[len(qword)], target[0])
    require(y < x < z < s * s * y, "y < x < z < s * s * y")
    require(x == (s * y + z) / (s + 1), "x == (s * y + z) / (s + 1)")
    require(math.gcd(s + 1, a + b) == 1, "math.gcd(s + 1, a + b) == 1")
    require(
        all((v.denominator == 1 for v in source + target)),
        "all((v.denominator == 1 for v in source + target))",
    )
    require(max(target) < max(source), "max(target) < max(source)")
    position = 0
    for token in tokens:
        qrow = source[position]
        rrow = source[len(qword) + position]
        require(qrow < rrow < s * s * qrow, "qrow < rrow < s * s * qrow")
        require(
            target[position] == (s * qrow + rrow) / (s + 1),
            "target[position] == (s * qrow + rrow) / (s + 1)",
        )
        if token == "t":
            qpeak = source[position + 1]
            rpeak = source[len(qword) + position + 2 * j + 1]
            speak = target[position + j + 1]
            require(qpeak > rpeak, "qpeak > rpeak")
            require(
                speak == (qpeak + s * rpeak) / (s + 1),
                "speak == (qpeak + s * rpeak) / (s + 1)",
            )
            position += 2 * j + 1
        else:
            position += 1
    af, bf, cf = affine(source_word)
    ao, bo, co = affine(target_word * 2)
    require(af == ao and bf == bo, "af == ao and bf == bo")
    require(
        (s * b + a) * cf + c * bf == af * c + (s + 1) * b * co,
        "(s * b + a) * cf + c * bf == af * c + (s + 1) * b * co",
    )
    return {
        "tokens": tokens,
        "j": j,
        "offset": offset,
        "Q": "".join(map(str, qword)),
        "R": "".join(map(str, rword)),
        "S": "".join(map(str, sword)),
        "source": str(y),
        "target": str(x),
        "source_max": str(max(source)),
        "target_max": str(max(target)),
        "negative_center": str(Fraction(-offset * c, a - b)),
        "source_word": "".join(map(str, source_word)),
        "target_word": "".join(map(str, target_word)),
    }


def main():
    counts = {1: 0, 3: 0}
    examples = []
    for length in range(1, 12):
        for parts in itertools.product("01t", repeat=length):
            tokens = "".join(parts)
            if "t" not in tokens:
                continue
            row = check(tokens, 1)
            if row:
                counts[1] += 1
                if len(examples) < 3 and tokens.count("t") >= 2:
                    examples.append(row)
    for length in range(13):
        for bits in itertools.product("01", repeat=length):
            text = "".join(bits)
            for position in range(length + 1):
                tokens = text[:position] + "t" + text[position:]
                row = check(tokens, 3)
                if row:
                    counts[3] += 1
                    if not any((r["j"] == 3 for r in examples)):
                        examples.append(row)
    for tokens in ("1111111111t1111111111t", "11111111111tt1111111111"):
        row = check(tokens, 3)
        if row:
            counts[3] += 1
            examples.append(row)
    coverage = []
    for control in controls():
        word, _ = primitive_cycle(control["m"], control["q"])
        found = []
        for j in (1, 3):
            for copies in range(1, 5):
                n = copies * len(word)
                if n <= 2 * j or (n - 2 * j) % 2:
                    continue
                p = (n - 2 * j) // 2
                for phase in range(len(word)):
                    w = (word[phase:] + word[:phase]) * copies
                    if w[-2 * j :] != [0] * (2 * j):
                        continue
                    qword, rword = (w[:p], w[p : 2 * p])
                    a, b, _ = affine(qword)
                    ar, br, _ = affine(rword)
                    if a != ar or b != br or (not b < a < 2**j * b):
                        continue
                    tokens = parse(qword, rword, j)
                    if tokens:
                        found.append(
                            {"j": j, "copies": copies, "phase": phase, "tokens": tokens}
                        )
        coverage.append(
            {
                "q": control["q"],
                "minimum": control["m"],
                "word": "".join(map(str, word)),
                "found": found,
            }
        )
    out = {
        "complete_and_stated_counts": counts,
        "examples": examples,
        "control_cycle_coverage": coverage,
        "covered_control_cycles": sum((bool(r["found"]) for r in coverage)),
    }
    save("paired_word_test.json", json.dumps(out, indent=2) + "\n")
