"""First test: does a representable carry mean pay mixed-core heights?"""

import itertools
import json

from util.checks import require, save
from util.first_tests import affine


def rows(word, x, q):
    start = x
    values = []
    for bit in word:
        require(x % 2 == bit, "x % 2 == bit")
        values.append(x)
        x = (3 * x + q) // 2 if bit else x // 2
    require(x == start, "x == start")
    return values


def main():
    count = 0
    distinct_mean = 0
    failures = []
    successes = []
    by_length = {}
    for p in range(1, 14):
        before = count
        for k in range(1, p + 1):
            a, b = (3**k, 2**p)
            if not b < a < 2 * b:
                continue
            pool = {}
            for ones in itertools.combinations(range(p), k):
                word = [int(i in ones) for i in range(p)]
                c = affine(word)[2]
                require(c not in pool, "c not in pool")
                pool[c] = word
            determinant = 4 * b * b - a * a
            for c, qword in pool.items():
                for d, rword in pool.items():
                    if c == d or (2 * c + d) % 3:
                        continue
                    e = (2 * c + d) // 3
                    if e not in pool:
                        continue
                    sword = pool[e]
                    y = a * c + b * d
                    z = 4 * b * c + a * d
                    x = (a + 2 * b) * e
                    require(3 * x == 2 * y + z, "3 * x == 2 * y + z")
                    source = rows(qword + rword + [0, 0], y, determinant)
                    target = rows(sword + [0], x, determinant)
                    require(y < x < z, "y < x < z")
                    count += 1
                    distinct_mean += sword not in (qword, rword)
                    data = {
                        "Q": "".join(map(str, qword)),
                        "R": "".join(map(str, rword)),
                        "S": "".join(map(str, sword)),
                        "c": c,
                        "d": d,
                        "e": e,
                        "offset": determinant,
                        "y": y,
                        "z": z,
                        "x": x,
                        "source_max": max(source),
                        "target_max": max(target),
                    }
                    if max(target) >= max(source):
                        if len(failures) < 5:
                            failures.append(data)
                    elif len(successes) < 5:
                        successes.append(data)
        by_length[p] = count - before
    output = {
        "tested_triples": count,
        "distinct_mean": distinct_mean,
        "by_core_length": by_length,
        "height_failures": failures,
        "height_success_examples": successes,
    }
    save("carry_average_test.json", json.dumps(output, indent=2) + "\n")
