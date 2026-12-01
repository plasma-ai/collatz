#!/usr/bin/env python3
"""Checks for L13532: the block energy of parity words and the exponent 0.96927697.

T is the shortcut map: x/2 for even x and (3x + 1)/2 for odd x. For a residue
n modulo 2^b, a(n) is the number of odd terms among n, T(n), ..., T^(b-1)(n).
E_b(z) is the sum of z^(a(n_1) + a(n_2) + a(n_3) + a(n_4)) over the quadruples
of residues modulo 2^b with n_1 + n_2 = n_3 + n_4 (mod 2^b). B(z) = log2(1 + z)
and F(z) = log2 E_16(z)/64. The retained file assets/energy_16.txt holds the
65 coefficients of E_16.

Checks:

1. The polynomial E_16. It is recomputed here, exactly, from the definition
   by a second method: for each pair of counts the cyclic convolution of the
   two indicator functions is formed by a floating-point transform and
   rounded to integers (the largest distance to an integer is checked), and
   the squares of the resulting polynomials are summed in integers. The
   result equals the retained coefficients, which sum to 2^48. When a C
   compiler is present, util/energy.c, which counts pairs directly, is
   compiled and run, and its output equals the retained file byte for byte.
2. Small cases. At 6 letters the same method agrees with the literal sum
   over the quadruples; E_1 = 1 + 6 z^2 + z^4.
3. Clause (a). E_(b+c)(z) <= E_b(z) E_c(z) for all b + c <= 12 at five
   rational z; and, for 400 pseudo-random choices of weights on 3 positions
   followed by a block of 3 positions of one weight, the weighted number of
   quadruples modulo 2^6 is at most E_3(z) times that modulo 2^3, in exact
   rationals.
4. Lemma 2.1 on every word of at most 12 letters: with g the least integer
   such that every suffix has 3^(ones) <= 2^(length + g), the offset is at
   most r 2^(r + g - 1).
5. The fourth chunk in a small case: for R = 6, M = 2^7 and D = 3^5, every
   quadruple of words of 6 letters with 3 ones whose exact bins are in the
   relation modulo M has its residues in the relation modulo 2^6.
6. The two rows, in ball arithmetic: x <= 4 (B(z) - F(z)), x <= 4 log_3 u,
   B(zu) - B(z) - log_3 u < 0, F(zu) - F(z) - log_3 u < 0, and the slope and
   intercept of each row are at least (B - 1)/log2 z and
   (sigma + gamma_0 B - rho x)/log2 z, with eta = 10^-7, rho = 1/(6 + 8 eta),
   gamma_0 = (1 + eta) rho and sigma = 3072303/10^8. The values
   4 (B - F) = 0.99972062368... and 0.99969560672...; at z = 1.48 the
   saving per letter B - F = 0.24992..., against 0.24949... for single
   letters, (1 - log2(1 + (2p - 1)^4))/4 with p = z/(1 + z).
7. The clock, in exact fractions: V_34 < 0.499997826 and C_34 < 15.880346082;
   C_k + V_k - 0.333333288888 < 15.63 for k <= 33; and the constants used:
   log2 3 < 1.584962500722, gamma_0 > 0.166666661111, 2 rho > 0.333333288888,
   (3 + 4 eta) rho = 1/2, 32 a < 18 and 32 a log2 3 + 4 < 32 for both slopes.
8. The numbers of the remarks: E = H_2(1/log2 3) = 0.949955..., and
   (1 + 2E)/3 = 0.966637..., 1/(2 - E) = 0.952340....

What the run cannot show. Clause (b) is asymptotic and its threshold is not
effective; the run checks the finite inequalities that its proof uses, not
the bound itself.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13532_block_energy_half_floor/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import random
import shutil
import subprocess
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

import numpy as np
from flint import arb, ctx

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ASSET = HERE / 'assets' / 'energy_16.txt'
OUTPUT = HERE / 'output'
SOURCE = HERE / 'util' / 'energy.c'

ETA = Fraction(1, 10**7)
RHO = 1 / (6 + 8 * ETA)
GAMMA = (1 + ETA) * RHO
SIGMA = Fraction(3072303, 10**8)
BETA_UP = Fraction(1584962500722, 10**12)
GAMMA_LOW = Fraction(166666661111, 10**12)
TWO_RHO_LOW = Fraction(333333288888, 10**12)

# stages, z, u, x, slope, intercept
ROWS = (
    (1, Fraction(1468, 1000), Fraction(1315973033, 10**9), Fraction(9997206236, 10**10),
     Fraction(547695795835, 10**12), Fraction(146838285551, 10**12)),
    (32, Fraction(1480, 1000), Fraction(1315963991, 10**9), Fraction(9996956067, 10**10),
     Fraction(548694607861, 10**12), Fraction(145858455647, 10**12)),
)


def shortcut(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def odd_counts(bits: int) -> list[int]:
    """Return a(n) for every residue n modulo 2^bits."""
    counts = []
    for n in range(1 << bits):
        x, odd = n, 0
        for _ in range(bits):
            odd += x % 2
            x = shortcut(x)
        counts.append(odd)
    return counts


def energy_by_transform(bits: int) -> tuple[list[int], float]:
    """Return the coefficients of E_bits and the largest rounding distance met."""
    counts = np.array(odd_counts(bits))
    transforms = [np.fft.rfft((counts == k).astype(np.float64)) for k in range(bits + 1)]
    size = 1 << bits
    pairs = np.zeros((2 * bits + 1, size), dtype=np.int64)
    worst = 0.0
    for first in range(bits + 1):
        for second in range(first, bits + 1):
            real = np.fft.irfft(transforms[first] * transforms[second], n=size)
            whole = np.rint(real)
            worst = max(worst, float(np.max(np.abs(real - whole))))
            pairs[first + second] += whole.astype(np.int64) * (1 if first == second else 2)
    energy = [0] * (4 * bits + 1)
    for first in range(2 * bits + 1):
        for second in range(2 * bits + 1):
            energy[first + second] += int(np.dot(pairs[first], pairs[second]))
    return energy, worst


def energy_by_definition(bits: int) -> list[int]:
    """Return the coefficients of E_bits by the literal sum over the quadruples."""
    counts = odd_counts(bits)
    size = 1 << bits
    energy = [0] * (4 * bits + 1)
    for first, second, third in product(range(size), repeat=3):
        fourth = (first + second - third) % size
        energy[counts[first] + counts[second] + counts[third] + counts[fourth]] += 1
    return energy


def value(coefficients: list[int], z: Fraction) -> Fraction:
    """Return the value of a polynomial at a rational."""
    return sum((c * z**k for k, c in enumerate(coefficients)), Fraction(0))


def read_asset() -> list[int]:
    """Return the retained coefficients of E_16."""
    lines = ASSET.read_text().split('\n')
    if lines[0] != 'b 16':
        raise ValueError('assets/energy_16.txt: bad header')
    return [int(line.split()[1]) for line in lines[1:] if line]


def check_polynomial(checker: Checker) -> list[int]:
    """Check the retained polynomial against two computations."""
    retained = read_asset()
    computed, worst = energy_by_transform(16)
    checker.check('the transforms of check 1 are within 0.01 of integers', worst < 0.01)
    checker.check('E_16, recomputed by the second method, equals the retained coefficients', computed == retained)
    checker.check('the coefficients are nonnegative, 65 in number, and sum to 2^48',
                  len(retained) == 65 and min(retained) >= 0 and sum(retained) == 2**48)
    compiler = shutil.which('cc')
    if compiler is not None:
        OUTPUT.mkdir(exist_ok=True)
        binary = OUTPUT / 'energy'
        subprocess.run(  # noqa: S603 -- the compiler on this folder's own source, no shell
            [compiler, '-O2', '-o', str(binary), str(SOURCE)], check=True
        )
        done = subprocess.run(  # noqa: S603 -- the program just compiled, no shell
            [str(binary), '16'], check=True, capture_output=True
        )
        checker.check('util/energy.c, run again, writes the retained file byte for byte',
                      done.stdout == ASSET.read_bytes())
    return retained


def check_small(checker: Checker) -> dict[int, list[int]]:
    """Check the second method against the definition, and return the energies up to 12 letters."""
    energies = {bits: energy_by_transform(bits)[0] for bits in range(1, 13)}
    checker.check('E_1 = 1 + 6 z^2 + z^4', energies[1] == [1, 0, 6, 0, 1])
    checker.check('at 6 letters the second method agrees with the sum over the quadruples',
                  energies[6] == energy_by_definition(6))
    return energies


def weighted_quadruples(bits: int, weights: list[Fraction]) -> Fraction:
    """Return the weighted number of quadruples modulo 2^bits, with one weight for each position."""
    size = 1 << bits
    weight = []
    for n in range(size):
        x, w = n, Fraction(1)
        for position in range(bits):
            if x % 2:
                w *= weights[position]
            x = shortcut(x)
        weight.append(w)
    pair = [Fraction(0)] * size
    for first in range(size):
        for second in range(size):
            pair[(first + second) % size] += weight[first] * weight[second]
    return sum((p * p for p in pair), Fraction(0))


def check_clause_a(checker: Checker, energies: dict[int, list[int]]) -> None:
    """Check the submultiplicativity and the block form of clause (a)."""
    points = (Fraction(1, 2), Fraction(1), Fraction(367, 250), Fraction(37, 25), Fraction(5, 2))
    checker.check(
        'E_(b+c)(z) <= E_b(z) E_c(z) for b + c <= 12 at five rational z',
        all(
            value(energies[b + c], z) <= value(energies[b], z) * value(energies[c], z)
            for b in range(1, 12)
            for c in range(1, 12 - b + 1)
            for z in points
        ),
    )
    generator = random.Random(13532)
    good = True
    for _ in range(400):
        head = [Fraction(generator.randint(0, 30), 10) for _ in range(3)]
        z = Fraction(generator.randint(0, 30), 10)
        whole = weighted_quadruples(6, [*head, z, z, z])
        good = good and whole <= value(energies[3], z) * weighted_quadruples(3, head)
    checker.check('the block form of clause (a) on 400 choices of weights, 3 + 3 positions', good)


def offset(word: tuple[int, ...]) -> int:
    """Return C(w)."""
    ones = sum(word)
    seen = 0
    total = 0
    for position, letter in enumerate(word):
        if letter:
            seen += 1
            total += 2**position * 3 ** (ones - seen)
    return total


def trim(word: tuple[int, ...]) -> int:
    """Return the least integer g >= 0 with 3^(ones) <= 2^(length + g) for every suffix."""
    need = 0
    ones = 0
    for length, letter in enumerate(reversed(word), start=1):
        ones += letter
        while 3**ones > 2 ** (length + need):
            need += 1
    return need


def check_trimmed(checker: Checker) -> None:
    """Check Lemma 2.1 on every word of at most 12 letters."""
    good = True
    for length in range(1, 13):
        for word in product((0, 1), repeat=length):
            good = good and 2 * offset(word) <= length * 2 ** (length + trim(word))
    checker.check('a g-trimmed word of r <= 12 letters has offset at most r 2^(r + g - 1)', good)


def check_fourth_chunk(checker: Checker) -> None:
    """Check that exact bins in relation give residues in relation, in a small case."""
    length, modulus, ternary = 6, 2**7, 3**5
    inverse = pow(ternary, -1, modulus)
    words = [word for word in product((0, 1), repeat=length) if sum(word) == 3]
    bins = [(-inverse * offset(word)) % modulus for word in words]
    residues = [(-pow(27, -1, 2**length) * offset(word)) % 2**length for word in words]
    good = True
    for first, second, third, fourth in product(range(len(words)), repeat=4):
        if (bins[first] + bins[second] - bins[third] - bins[fourth]) % modulus == 0:
            good = good and (residues[first] + residues[second] - residues[third] - residues[fourth]) % 2**length == 0
    checker.check('the fourth chunk: exact bins in relation modulo M give residues in relation, a small case', good)


def ball(x: Fraction) -> arb:
    """Return a rational as a ball."""
    return arb(x.numerator) / x.denominator


def log2_ball(x: arb) -> arb:
    """Return log2 of a positive ball."""
    return x.log() / arb(2).log()


def check_rows(checker: Checker, retained: list[int]) -> None:
    """Check the inequalities (3.1) and (4.1) of the proof for the two rows."""

    def big(z: Fraction) -> arb:
        return log2_ball(1 + ball(z))

    def small(z: Fraction) -> arb:
        p, q = z.numerator, z.denominator
        total = sum(c * p**k * q ** (64 - k) for k, c in enumerate(retained))
        return (log2_ball(arb(total)) - 64 * log2_ball(arb(q))) / 64

    tilt = Fraction(37, 25)
    odds = ball(tilt) / (1 + ball(tilt))
    single = (1 - log2_ball(1 + (2 * odds - 1) ** 4)) / 4
    checker.check(
        'at z = 1.48 the saving per letter is 0.24992... on blocks of 16 and 0.24949... on single letters',
        bool(abs(big(tilt) - small(tilt) - arb('0.249924')) < arb('1e-6'))
        and bool(abs(single - arb('0.249494')) < arb('1e-6')),
    )
    beta = log2_ball(arb(3))
    pins = (arb('0.99972062368'), arb('0.99969560672'))
    for (_, z, u, x, slope, intercept), pin in zip(ROWS, pins, strict=True):
        price = log2_ball(ball(u)) / beta
        saving = 4 * (big(z) - small(z))
        checker.check(f'z = {z}: x <= 4 (B - F) = {float(pin)}... and x <= 4 log_3 u',
                      bool(ball(x) <= saving) and bool(ball(x) <= 4 * price)
                      and bool(abs(saving - pin) < arb('1e-11')))
        excess_b = big(z * u) - big(z) - price
        excess_f = small(z * u) - small(z) - price
        checker.check(f'z = {z}: the two excesses at the marked tilt are negative',
                      bool(excess_b < 0) and bool(excess_f < arb('-0.0000857')))
        checker.check(f'z = {z}: the slope and the intercept of the row satisfy (4.1)',
                      bool((big(z) - 1) / log2_ball(ball(z)) <= ball(slope))
                      and bool((ball(SIGMA) + ball(GAMMA) * big(z) - ball(RHO) * ball(x)) / log2_ball(ball(z))
                               <= ball(intercept)))


def check_clock(checker: Checker) -> None:
    """Check the clock of section 6 in exact fractions, and its constants."""
    height, clock, early = Fraction(1), Fraction(0), Fraction(0)
    for stages, _, _, _, slope, intercept in ROWS:
        for _ in range(stages):
            early = max(early, clock + height - TWO_RHO_LOW)
            allowed = slope * height + intercept
            clock += allowed
            height = BETA_UP * allowed - GAMMA_LOW
    checker.check('after 33 stages V_34 < 0.499997826 and C_34 < 15.880346082',
                  height < Fraction(499997826, 10**9) and clock < Fraction(15880346082, 10**9))
    checker.check('C_k + V_k - 0.333333288888 < 15.63 for k <= 33', early < Fraction(1563, 100))
    beta = log2_ball(arb(3))
    checker.check(
        'log2 3 < 1.584962500722, gamma_0 > 0.166666661111, 2 rho > 0.333333288888, (3 + 4 eta) rho = 1/2',
        bool(beta < ball(BETA_UP)) and GAMMA > GAMMA_LOW and 2 * RHO > TWO_RHO_LOW
        and (3 + 4 * ETA) * RHO == Fraction(1, 2),
    )
    checker.check(
        '32 a < 18 and 32 a log2 3 + 4 < 32 for both slopes',
        all(32 * slope < 18 and bool(32 * ball(slope) * beta + 4 < 32) for _, _, _, _, slope, _ in ROWS),
    )


def check_remarks(checker: Checker) -> None:
    """Check the numbers of the remarks on the ceiling of the calculation."""
    theta = 1 / log2_ball(arb(3))
    entropy = -theta * log2_ball(theta) - (1 - theta) * log2_ball(1 - theta)
    checker.check(
        'E = 0.949955..., (1 + 2E)/3 = 0.966637..., 1/(2 - E) = 0.952340...',
        bool(abs(entropy - arb('0.949955')) < arb('1e-6'))
        and bool(abs((1 + 2 * entropy) / 3 - arb('0.966637')) < arb('1e-6'))
        and bool(abs(1 / (2 - entropy) - arb('0.952340')) < arb('1e-6')),
    )


def main() -> int:
    """Run every check and return the exit status."""
    evidence_parser(__doc__.split('\n')[0], quick=False).parse_args()
    checker = Checker()
    ctx.prec = 300
    retained = check_polynomial(checker)
    energies = check_small(checker)
    check_clause_a(checker, energies)
    check_trimmed(checker)
    check_fourth_chunk(checker)
    check_rows(checker, retained)
    check_clock(checker)
    check_remarks(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
