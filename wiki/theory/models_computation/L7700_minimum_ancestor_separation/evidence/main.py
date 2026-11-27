"""Recompute the full precision-one minimum-ancestor separation.

Requires a C++17 compiler with unsigned 128-bit temporaries. The compiler and
all numerical/path bounds are mandatory: missing or exhausted limits fail.
Both normal and --quick invocations perform the same complete finite check.
"""

import json
from pathlib import Path
import shutil
import subprocess

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise ValueError(message)


def v3(n):
    require(n > 0, 'positive valuation argument')
    k = 0
    while n % 3 == 0:
        k += 1
        n //= 3
    return k


def step(n):
    require(n > 1, 'halt guard')
    return (3 * n + 1) // 2 if n & 1 else n // 2


def inverse_macro(n, a):
    require(n > 1 and n & 1 and a >= 1, 'odd positive inverse input')
    numerator = 2**a * n - 1
    require(numerator % 3 == 0, 'integer inverse guard')
    predecessor = numerator // 3
    check = predecessor
    for _ in range(a):
        check = step(check)
    require(check == n, 'literal inverse clocks')
    return predecessor


def verify():
    here = Path(__file__).resolve().parent
    output = here / 'output'
    output.mkdir(exist_ok=True)
    compiler = shutil.which('clang++') or shutil.which('g++')
    require(compiler is not None, 'C++ compiler required')
    binary = output / 'ancestor_union'
    subprocess.run(
        [
            compiler,
            '-O3',
            '-std=c++17',
            str(here / 'util/ancestor_union.cpp'),
            '-o',
            str(binary),
        ],
        check=True,
    )

    def query(target, bound):
        run = subprocess.run(
            [str(binary), str(target), str(bound)],
            check=True,
            capture_output=True,
            text=True,
        )
        result = json.loads(run.stdout)
        require(result['target'] == target and result['bound'] == bound, 'bound query')
        return result

    positive = query(23, 23)
    require(
        positive['found'] and positive['start'] == 15 and positive['path'] == [15, 23],
        'positive ancestor control',
    )
    negative = query(27, 27)
    require(
        not negative['found'] and negative['resolved_starts'] == 26,
        'finite negative control',
    )
    z, x, y, p = 59273317, 79031089, 5057989717, 15400959
    require(inverse_macro(z, 2) == x and inverse_macro(z, 8) == y, 'common meeting')
    require(x < y and v3(y - x) == 1, 'precision-one collision')
    require(v3(x + 1) == v3(y + 1) == 0, 'canonical heads')
    h = inverse_macro(y, 2)
    require(v3(h + 1) == 15, 'canonical inverse tail length')
    for _ in range(15):
        h = inverse_macro(h, 1)
    require(h == p and v3(p + 1) == 0, 'smaller canonical ancestor of y')
    forward = p
    for _ in range(17):
        forward = step(forward)
    require(forward == y, 'seventeen-clock witness')
    exclusion = query(x, x)
    require(
        not exclusion['found'] and exclusion['resolved_starts'] == x - 1,
        'all smaller starts avoid x and reach one',
    )
    print(
        json.dumps(
            {'x_rank': x + 1, 'y_rank_upper_bound': p + 1, 'exclusion': exclusion},
            sort_keys=True,
        )
    )


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        verify()
    except (ValueError, OSError, subprocess.SubprocessError, KeyError) as error:
        checker.check('complete minimum-ancestor separation', False, str(error))
    else:
        checker.check('complete minimum-ancestor separation', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
