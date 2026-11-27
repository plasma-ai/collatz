"""First test outside the negative-center class, on fixed ordinary controls."""

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
from util.operations import history, operation, serial, val, verify_operation

HERE = Path(__file__).resolve().parent


def main():
    counts = Counter()
    examples = []
    descents = []
    for n in range(7, 10000, 4):
        if n % 3 == 2:
            continue
        h, rows, loops = history(n)
        counts['sources'] += 1
        counts['loops'] += len(loops)
        for loop in loops:
            if loop['v3k'] < 0:
                continue
            counts['nonnegative_center'] += 1
            if len(examples) < 5:
                examples.append(dict(n=n, loop=loop))
            for direction in ['insert', 'delete']:
                z = operation(h, loop, direction)
                if z.denominator == 1 and 0 <= z < h:
                    counts['ordinary_descent'] += 1
                    counts['floor_descent'] += bool(loop['floor'])
                    verify_operation(F(h), z, loop, direction)
                    if len(descents) < 10:
                        descents.append(
                            dict(
                                n=n,
                                loop=loop,
                                direction=direction,
                                h_new=int(z),
                                n_new=int(2 * z + 1),
                            )
                        )
    result = dict(
        scope='7 <= n < 10000; n = 3 mod 4; n != 2 mod 3; before either track reaches 1',
        counts=dict(counts),
        examples=examples,
        descents=descents,
    )
    print(json.dumps(result, default=serial), flush=True)
    return result


if __name__ == '__main__':
    main()
