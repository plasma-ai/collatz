"""Check the exact repeated-word instance of L1123.

Uses python-flint exact rational polynomials and tools.Checker. Recomputes
the word, conductor, gcd, integral monic relation for eta and the separate
product-order divisibility. This takes seconds. The universal conclusion
for all additive representatives follows from the proof's finite-order
argument, not a finite search. From the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1123_repeated_word_norm_masking/evidence/main.py
"""

from math import comb, gcd

from flint import fmpq, fmpq_poly

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    word = [1, 2, 2] * 5
    k, a = len(word), sum(word)
    delta = 2**a - 3**k
    prefix, rho = 0, 0
    coefficients = [0] * k
    for j, exponent in enumerate(word):
        coefficients[k - 1 - j] = 2**prefix
        rho = 3 * rho + 2**prefix
        prefix += exponent
    g = gcd(delta, rho)
    require(
        (k, a, delta, rho, g) == (15, 25, 19205525, 88345415, 3841105),
        'full arithmetic data',
    )
    require(delta // g == 5 and k % 5 == 0 and delta % 25 == 0, 'masking hypotheses')
    z = fmpq_poly([0, 1])
    mod, beta = z**k - 2**a, z - 3
    d, inverse, _ = beta.xgcd(mod)
    require(d == 1, 'beta regular')
    eta = g * inverse % mod
    c = [0] * (k + 1)
    c[k] = 1
    for j in range(1, k + 1):
        numerator = comb(k, j) * 3 ** (k - j) * g**j
        require(numerator % delta == 0, 'monic relation coefficient integral')
        c[k - j] = -numerator // delta
    value = fmpq_poly([])
    for coefficient in reversed(c):
        value = (value * eta + coefficient) % mod
    require(value == 0, 'eta satisfies retained monic formula')
    require(abs(mod.resultant(beta)) == delta, 'beta attains the threshold')
    base = z**3 - 32
    cofactor, remainder = divmod(mod, base)
    require(remainder == 0, 'repeat factors exactly')
    p = fmpq_poly(coefficients)
    require(p == (z**2 + 2 * z + 8) * cofactor, 'word polynomial repeated factor')
    require(cofactor % base == 5 * 2**20, 'base restriction has factor five')
    require(
        (beta * (z**2 + 3 * z + 9) - 5) % base == 0, 'five is beta divisible on base'
    )
    require(p % cofactor == 0 and rho % delta != 0, 'overorder hides original defect')
    values = [fmpq(23, 5), fmpq(37, 5), fmpq(29, 5)]
    for j, e in enumerate([1, 2, 2]):
        require(
            (3 * values[j] + 1) / 2**e == values[(j + 1) % 3], 'positive rational cycle'
        )
    require(min(values) > 3 and max(values) < 2 * min(values), 'size and spread')
    require(
        (values[0] + 1) / 4 == fmpq(7, 5) and (values[2] + 1) / 2 == fmpq(17, 5),
        'block quotients',
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
