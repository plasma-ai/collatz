"""Exact source-3 relative-return certificates and periodic full products.

Run from the repository root with uv run --no-sync python -O and this
file's repository-relative path. Default and --quick agree. Standard
library and tools only; under ten seconds and 100 MiB; writes nothing.
Q(beta), beta^2=3 beta-1, evaluates the full numerator and geometric
denominator coefficients. The retained rational trial is checked without
repeating its numerical discovery. Analytic scope is proved in _proof.md.
"""

import json
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

from tools import Checker, evidence_parser


@dataclass(frozen=True)
class Quadratic:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    def __add__(self, other):
        other = other if isinstance(other, Quadratic) else Quadratic(other)
        return Quadratic(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Quadratic(-self.a, -self.b)

    def __sub__(self, other):
        other = other if isinstance(other, Quadratic) else Quadratic(other)
        return self + -other

    def __mul__(self, other):
        other = other if isinstance(other, Quadratic) else Quadratic(other)
        return Quadratic(self.a * other.a - self.b * other.b,
                         self.a * other.b + self.b * other.a + 3 * self.b * other.b)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if not isinstance(exponent, int) or exponent < 0:
            raise ValueError("nonnegative integer exponent required")
        out = Quadratic(1)
        for _ in range(exponent):
            out = out * self
        return out

    def interval(self, lo, hi):
        return sorted((self.a + self.b * lo, self.a + self.b * hi))


BETA = Quadratic(0, 1)
LAMBDA = Quadratic(3, -1)
INVERSE_SQRT_FIVE = Quadratic(F(3, 5), F(-2, 5))


def orbit(n, count, a=3, c=1):
    states = []
    for _ in range(count):
        states.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return states


def full_weight(states, dilation):
    out = Counter({(0, 0): 1})
    for t, x in enumerate(states):
        for r, y in enumerate(states):
            out[t - r, dilation * (x - y)] += 1
    return out


def ratio_factory(states):
    weights = {d: full_weight(states, d) for d in (2, 3)}

    @lru_cache(None)
    def coefficient(d, k, ell):
        answer = Quadratic()
        for (time, spatial), multiplicity in weights[d].items():
            j = k - time
            if ell - spatial == 2 * d * j:
                answer += multiplicity * (-BETA) ** abs(j)
        return answer * INVERSE_SQRT_FIVE

    return coefficient


def certificate(coefficient, trial):
    def total(k, ell):
        return coefficient(2, k, ell) + coefficient(3, k, ell)

    linear = Quadratic()
    quadratic = Quadratic()
    for k, ell, value in trial:
        linear += value * (coefficient(2, k, ell) - coefficient(3, k, ell))
        for j, spatial, other in trial:
            moment = F(1, 2) * (total(k + j, ell + spatial)
                                + total(k - j, ell - spatial))
            quadratic += value * other * moment
    saving = F(1, 4) * (2 * linear - quadratic)
    return saving, LAMBDA * (coefficient(2, 0, 0) - saving)


def periodic_product(n, a, c, period, count):
    states = orbit(n, count, a, c)
    product = Counter()
    for t, x in enumerate(states):
        product[t, x] += 1
        product[t + period, x] -= 1
    return 2 + sum(value * value for value in product.values())


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    lo = F(3819660112501051517, 10**19)
    hi = F(3819660112501051518, 10**19)
    checker.check("isolating interval for the smaller root beta",
                  0 < lo < hi < 1 and lo * lo - 3 * lo + 1 > 0
                  and hi * hi - 3 * hi + 1 < 0)
    states = orbit(3, 5)
    checker.check("literal source includes the entire even return",
                  states == [3, 5, 8, 4, 2])
    coefficient = ratio_factory(states)
    z = Quadratic(F(14, 5), F(-6, 5))
    checker.check("both complete ratio means", coefficient(2, 0, 0) == z
                  and coefficient(3, 0, 0) == z)
    moments = [((2, 1, 6), Quadratic(F(1, 5), F(1, 5))),
               ((3, 1, 6), Quadratic(F(-6, 5), F(9, 5))),
               ((2, 2, 12), Quadratic()),
               ((3, 2, 12), Quadratic(F(9, 5), F(-21, 5)))]
    for key, expected in moments:
        checker.check(f"full rational Fourier coefficient {key}",
                      coefficient(*key) == expected)
    forced = LAMBDA * z
    checker.check("retaining the old correction costs more than six",
                  forced == Quadratic(F(36, 5), F(-14, 5))
                  and forced.interval(lo, hi)[0] > 6)
    saving, upper = certificate(coefficient, [(1, 6, F(1, 3))])
    checker.check("one-cosine saving and strict full-energy improvement",
                  saving == Quadratic(F(47, 360), F(-63, 360))
                  and upper == Quadratic(F(2514, 360), F(-961, 360))
                  and saving.interval(lo, hi)[0] > 0
                  and upper.interval(lo, hi)[1] < F(1491, 250) < 6)
    data = json.loads((Path(__file__).parent / "assets" / "rational_trial.json").read_text())
    checker.check("retained certificate source and full-return domain",
                  data["source"] == 3 and data["cuts"] == [2, 5]
                  and data["dilations"] == [2, 3])
    trial = [(row["k"], row["ell"], F(row["coefficient"])) for row in data["trial"]]
    checker.check("nonempty distinct integer cosine modes",
                  len(trial) == 25 and len({(k, ell) for k, ell, _ in trial}) == 25
                  and all(isinstance(k, int) and isinstance(ell, int) and k > 0
                          for k, ell, _ in trial))
    saving, upper = certificate(coefficient, trial)
    checker.check("retained larger rational trial certifies its entire upper bound",
                  saving.interval(lo, hi)[0] > 0
                  and upper == Quadratic(F(211533283, 33554432), F(-297792833, 134217728))
                  and upper.interval(lo, hi)[1] < F(545671, 100000))
    for n, a, c, period in ((1, 3, -1, 1), (1, 3, 1, 2),
                             (5, 3, -1, 3), (13, 5, 1, 7)):
        checker.check(f"complete period-{period} product for ({n},{a},{c})",
                      periodic_product(n, a, c, period, 3 * period + 1) == 2 + 2 * period)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
