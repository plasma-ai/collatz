"""First test of extending closed double-core balancing to two native cores."""

import itertools
import json
import math

from util.checks import require, save
from util.closed_core_test import fixed_cycle
from util.first_tests import affine


def first_crossing_word(word):
    a = 1
    for n, bit in enumerate(word, 1):
        a *= 3 if bit else 1
        if a < 2**n:
            return n == len(word)
    return False


def main():
    tested = 0
    failures = []
    for p in range(1, 10):
        for k in range(1, p + 1):
            a, b = (3**k, 2**p)
            if not b < a < 2 * b:
                continue
            pool = []
            for ones in itertools.combinations(range(p), k):
                word = [int(i in ones) for i in range(p)]
                pool.append((word, affine(word)[2]))
            for (qword, c), (rword, d) in itertools.product(pool, repeat=2):
                if qword == rword:
                    continue
                sourceword = qword + rword + [0, 0]
                if not first_crossing_word(sourceword):
                    continue
                targetword = qword + [0] + rword + [0]
                determinant = 4 * b * b - a * a
                carry = a * c + b * d
                offset = determinant // math.gcd(determinant, carry)
                source = fixed_cycle(sourceword, offset)
                target = fixed_cycle(targetword, offset)
                require(
                    all((x.denominator == 1 for x in source)),
                    "all((x.denominator == 1 for x in source))",
                )
                require(source[0] == min(source), "source[0] == min(source)")
                require(
                    (target[0].denominator == 1) == (offset * d % determinant == 0),
                    "(target[0].denominator == 1) == (offset * d % determinant == 0)",
                )
                tested += 1
                if target[0].denominator > 1 and max(target) < max(source):
                    failures.append(
                        {
                            "Q": "".join(map(str, qword)),
                            "R": "".join(map(str, rword)),
                            "A": a,
                            "B": b,
                            "C_Q": c,
                            "C_R": d,
                            "offset": offset,
                            "source": str(source[0]),
                            "source_maximum": str(max(source)),
                            "target": str(target[0]),
                            "target_maximum": str(max(target)),
                            "source_word": "".join(map(str, sourceword)),
                            "target_word": "".join(map(str, targetword)),
                        }
                    )
                    if len(failures) == 3:
                        out = {
                            "tested_before_three_witnesses": tested,
                            "witnesses": failures,
                        }
                        save("mixed_core_test.json", json.dumps(out, indent=2) + "\n")
                        return
    raise AssertionError("no counterexample in the stated first-test box")
