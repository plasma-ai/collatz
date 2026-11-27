"""Exploratory r^5 price test, after linear and quadratic prices failed.

Each tested integer is one fixed source through a complete pair of orbits.
An unfinished orbit is explicitly unresolved, not counted as passing.
"""

import json
import math
import random
from pathlib import Path

from .obligations import require


def test(r, limit=20000):
    require(r >= 4 and r % 2 == 0, "r >= 4 and r % 2 == 0")
    z, y, K = (3 * r // 2, r // 2, 1)
    pow3 = [1]
    maximum = (0, 0, 0, 0, 0)
    done = 0
    first_bad = None
    for t in range(1, limit + 1):
        while len(pow3) <= abs(K):
            pow3.append(3 * pow3[-1])
        if K >= 0:
            numerator = 5 * pow3[K] * y - 5 * z - 1
            denominator = 5 * pow3[K]
            g = math.gcd(abs(numerator), denominator)
            height = max(abs(numerator), denominator) // g
        else:
            numerator = 5 * y - pow3[-K] * (5 * z + 1)
            denominator = 5
            height = max(abs(numerator), denominator)
        if height > maximum[0]:
            maximum = (height, t, K, z, y)
        if height > r**5 and first_bad is None:
            first_bad = (t, K, z, y, height)
        if z in (2, 3) and y in (2, 3):
            done += 1
            if done == 4:
                return (maximum, first_bad, True)
        bs, bo = (int(z % 2 == 0), int(y % 2 == 0))
        K += bs - bo
        z = 3 * z // 2 if bs else (z + 1) // 2
        y = 3 * y // 2 if bo else (y + 1) // 2
    return (maximum, first_bad, False)


def main():
    random.seed(1032)
    cases = list(range(4, 100002, 2))
    cases += [
        2 * random.randrange(2, 1 << bits)
        for bits in (32, 64, 128, 256)
        for _ in range(100)
    ]
    for n in (38, 44):
        record_file = (
            Path(__file__).resolve().parents[1] / "assets" / f"records_{n}.json"
        )
        cases += [r for r, mask, debt in json.loads(record_file.read_text())[:100]]
    maximum = None
    failures = []
    unresolved = []
    for r in cases:
        m, bad, done = test(r)
        exponent = math.log(m[0]) / math.log(r)
        if maximum is None or exponent > maximum["exponent"]:
            maximum = dict(
                r=r,
                height=m[0],
                t=m[1],
                K=m[2],
                source_state=m[3],
                output_state=m[4],
                exponent=exponent,
            )
        if bad is not None and len(failures) < 10:
            failures.append(dict(r=r, witness=bad))
        if not done:
            unresolved.append(r)
    result = dict(
        cases=len(cases),
        completed=len(cases) - len(unresolved),
        unresolved=unresolved,
        fifth_power_failures=failures,
        largest_observed_exponent=maximum,
    )
    return result
