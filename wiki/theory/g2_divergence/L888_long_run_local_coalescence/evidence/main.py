"""Exact finite controls for L888's local coalescence classification.

Full and quick modes have the same small domain. Use the standard library
and tools; write no files. Infinite uniformity is proved in _proof.md.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Execute one actual positive shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def execute(n: int, length: int) -> tuple[int, tuple[int, ...]]:
    """Return the endpoint and actual guarded word."""
    word = []
    for _ in range(length):
        word.append(n % 2)
        n = step(n)
    return n, tuple(word)


def carry(word: tuple[int, ...]) -> int:
    """Calculate the affine constant without executing a path."""
    value = 0
    for i, bit in enumerate(word):
        if bit:
            value = 3 * value + 2**i
    return value


def threshold(e: int) -> int:
    """The sufficient analytic depth bound, with no sharpness assertion."""
    return (2 * e + 2) * (2 ** (e + 1) - 1)


def shadow(z: Fraction, e: int) -> tuple[int, int, Fraction]:
    """Stop at -1 or e+1 even steps; exceeding the proved bound fails."""
    count = time = 0
    while z != -1 and count <= e:
        if time >= threshold(e):
            raise RuntimeError('rational shadow exceeded the stated bound')
        odd = z.numerator % 2
        count += 1 - odd
        z = (3 * z + 1) / 2 if odd else z / 2
        time += 1
    return time, count, z


def expected_neighbors(n: int, d: int, e: int) -> dict[int, tuple[int, ...]]:
    """The exact candidate words in the statement."""
    result = {n: (1,) * d + (0,) * e}
    if e >= 2:
        result[n - 1] = (0,) + (1,) * (d - 1) + (0, 1) + (0,) * (e - 2)
        if n % 3 == 2:
            result[(n - 2) // 3] = (1,) * d + (0, 1) + (0,) * (e - 2)
    return result


def check_shadows(checks: Checker) -> None:
    """Enumerate every possible rational shadow for each e=1,...,7."""
    maximums = []
    height = termination = True
    for e in range(1, 8):
        maximum = 0
        for q in range(e + 1):
            for a in range(2 - 3**q * 2 ** (e - q), 1):
                z = Fraction(a - 1, 3**q)
                height &= max(abs(z.numerator), z.denominator) <= 3**e
                time, even, endpoint = shadow(z, e)
                termination &= endpoint == -1 or even == e + 1
                maximum = max(maximum, time)
        maximums.append(maximum)
    checks.check('all rational-shadow heights for e=1..7', height)
    checks.check('all shadows stop at -1 or the prescribed even count', termination)
    checks.check('exact finite stopping maxima 3,8,13,17,22,26,30',
                 maximums == [3, 8, 13, 17, 22, 26, 30])


def check_short_words(checks: Checker) -> None:
    """Enumerate every word, rather than using the shadow reduction."""
    guards = classification = True
    for e in range(1, 4):
        for d in range(1, 11):
            length = d + e
            u0 = pow(3**d, -1, 2**e)
            for offset in range(3):
                u = u0 + offset * 2**e
                n = 2**d * u - 1
                y, original = execute(n, length)
                guards &= original == (1,) * d + (0,) * e
                found = {}
                for word in product((0, 1), repeat=length):
                    weight = sum(word)
                    numerator = 2**length * y - carry(word)
                    m, remainder = divmod(numerator, 3**weight)
                    if remainder == 0 and 1 <= m <= n:
                        endpoint, actual = execute(m, length)
                        guards &= endpoint == y and actual == word
                        found[m] = word
                # These two finite shadow bounds are fully enumerated above.
                if d >= (3, 8, 13)[e - 1]:
                    classification &= found == expected_neighbors(n, d, e)
    checks.check('all-word endpoint enumeration and integer branch guards', guards)
    checks.check('short classifications above the enumerated shadow bounds',
                 classification)

    y, word = execute(21, 3)
    other, alternative = execute(6, 3)
    checks.check('depth-one exception: 21 and 6 meet with words 100 and 011',
                 y == other == 8 and word == (1, 0, 0)
                 and alternative == (0, 1, 1)
                 and 6 not in expected_neighbors(21, 1, 2))


def check_long_runs(checks: Checker) -> None:
    """Execute all candidates surviving the proved carry interval."""
    bounds = guards = complete = shadows = True
    for e in range(1, 6):
        for d in (threshold(e), threshold(e) + 1):
            u0 = pow(3**d, -1, 2**e)
            for offset in range(6):
                u = u0 + offset * 2**e
                n = 2**d * u - 1
                y, original = execute(n, d + e)
                guards &= original == (1,) * d + (0,) * e
                bounds &= n > 2**e
                found = {}
                for q in range(e + 1):
                    for a in range(2 - 3**q * 2 ** (e - q), 1):
                        m, remainder = divmod(n + a, 3**q)
                        if remainder or not 1 <= m <= n:
                            continue
                        endpoint, word = execute(m, d + e)
                        z = Fraction(a - 1, 3**q)
                        # Compare the first d bits literally; no 2-adic library.
                        for bit in word[:d]:
                            odd = z.numerator % 2
                            shadows &= bit == odd
                            z = (3 * z + 1) / 2 if odd else z / 2
                        if endpoint == y and sum(word) == d + q:
                            found[m] = word
                complete &= found == expected_neighbors(n, d, e)
                for m, word in expected_neighbors(n, d, e).items():
                    guards &= execute(m, d + e) == (y, word)
    checks.check('long controls meet the lower-weight exclusion threshold', bounds)
    checks.check('literal first-d parity agreement with rational shadows', shadows)
    checks.check('long-run competitors and both explicit guarded words', guards)
    checks.check('classification of all interval candidates at d=N_e,N_e+1', complete)


def main() -> int:
    """Recompute every finite leg and fail on any unmet check."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    check_shadows(checks)
    check_short_words(checks)
    check_long_runs(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
