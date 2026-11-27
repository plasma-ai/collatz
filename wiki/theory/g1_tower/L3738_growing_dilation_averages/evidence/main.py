"""Exact finite Fourier checks for complete growing-dilation corrections.

Run from the repository root with uv run --no-sync python -O and this
file's repository-relative path. Default and --quick agree. Standard
library and tools only; under ten seconds and 100 MiB; writes nothing.
Checks exact chain norms, correlation sums, growing-width repair, and
symbolic width/tail bounds on four fixed positive source prefixes.
The all-function and all-cut conclusions additionally use _proof.md.
"""

from collections import Counter
from fractions import Fraction as Q

from tools import Checker, evidence_parser


def chain(length):
    return {2 ** (length - 1 - j) * 3**j: Q(1, length) for j in range(length)}


def cosine_norm(coefficients):
    return sum((c * c / 2 for c in coefficients.values()), Q(0))


def mix(coefficients, width, a=3):
    result = Counter()
    for j in range(width + 1):
        dilation = 2 ** (width - j) * a**j
        for frequency, value in coefficients.items():
            result[frequency * dilation] += value / (width + 1)
    return dict(result)


def correlation(coefficients, lag, a=3):
    left = {frequency * 2**lag: value for frequency, value in coefficients.items()}
    right = {frequency * a**lag: value for frequency, value in coefficients.items()}
    return sum((value * right.get(frequency, Q(0)) / 2
                for frequency, value in left.items()), Q(0))


def orbit(n, count):
    states = []
    for _ in range(count):
        states.append(n)
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    return states


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for length in (1, 2, 3, 8, 16, 32):
        coefficients = chain(length)
        norm = cosine_norm(coefficients)
        diff = Counter({2 * frequency: value for frequency, value in coefficients.items()})
        for frequency, value in coefficients.items():
            diff[3 * frequency] -= value
        diff = {frequency: value for frequency, value in diff.items() if value}
        checker.check(f"length-{length} chain norm and exact unmatched endpoints",
                      norm == Q(1, 2 * length) and len(diff) == 2
                      and cosine_norm(diff) == Q(1, length * length))
        checker.check(f"length-{length} binary variance ratio",
                      cosine_norm(mix(coefficients, 1)) / norm == 1 - Q(1, 2 * length))
        width = 5 * length - 1
        batch_ratio = cosine_norm(mix(coefficients, width)) / norm
        formula = Q(length, width + 1) - Q(length * length - 1, 3 * (width + 1)**2)
        checker.check(f"length-{length} full growing-width repair",
                      batch_ratio == formula and Q(5, 4) * batch_ratio <= Q(1, 4))
    examples = [{1: Q(2), 2: Q(-3), 3: Q(4), 6: Q(1, 3), 9: Q(5, 7)}]
    examples += [chain(length) for length in (1, 2, 4, 12)]
    for number, coefficients in enumerate(examples):
        for a in (3, 5):
            for width in (1, 2, 4, 12, 24):
                expanded = cosine_norm(mix(coefficients, width, a))
                formula = ((width + 1) * cosine_norm(coefficients)
                           + 2 * sum(((width + 1 - lag) * correlation(coefficients, lag, a)
                                      for lag in range(1, width + 1)), Q(0))) / (width + 1)**2
                checker.check(f"correlation identity example {number}, a={a}, width={width}",
                              expanded == formula)
    checker.check("rational bounds exclude the time-only restart in the counterexample",
                  Q(21, 8) * Q(10, 9) < 3 and Q(1491, 250) * Q(1000, 999) < 6)
    for n, count in ((3, 5), (15, 8), (65535, 22), (13719698702457, 128)):
        states = orbit(n, count)
        spread = max(states) - min(states)
        for accuracy in (1, 2, 3):
            upper = count * count + 1
            eta = Q(1, 16 * accuracy * (count + 1))
            order = 8 * accuracy * (count + 1) * (count * count + 2)
            radius = order * spread
            bound = upper.bit_length()
            frequency_bound = radius.bit_length()
            width = (64 * accuracy**2 * (count + 1)**2
                     * (1 + 2 * frequency_bound) * (bound + 1)**2)
            checker.check(f"source {n}, cut {count}, m={accuracy}: tail and full overhead",
                          spread > 0 and Q(count * count + 2, 2 * (order + 1)) <= eta
                          and Q((1 + 2 * frequency_bound) * (bound + 1)**2,
                                width + 1) <= 4 * eta * eta
                          and 8 * upper * eta * eta <= Q(1, 32 * accuracy * accuracy))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
