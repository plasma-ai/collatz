"""Literal-word checks of the cyclic interface for one to three defects.

The deterministic box uses five circuits, all tuples of one, two or three
defects unequal to the repeated circuit, and runs in 0..2 with positive
total. Carries are built from the exponent letters. Fractions keep every
cyclic slope sum exact. These finite checks support identities and sign
estimates, not the universal conclusion. No assets or output files.
"""

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

CIRCUITS = ((1, 1), (2, 1), (3, 2), (4, 1), (5, 3))


def circuit_word(circuit):
    k, h = circuit
    return [1] * (k - 1) + [h + 1]


def carry(word):
    rho, prefix = 0, 0
    for exponent in word:
        rho = 3 * rho + (1 << prefix)
        prefix += exponent
    return rho, (1 << prefix) - 3 ** len(word)


def suffix_sums(slopes):
    sums = []
    for i in range(len(slopes)):
        total = term = Fraction(1)
        for j in range(1, len(slopes)):
            term *= slopes[(i - j) % len(slopes)]
            total += term
        sums.append(total)
    return sums


def check_bounded_defects(checker):
    flags = dict.fromkeys((
        "nonzero Wronskians at every reading",
        "literal composite transfer at every reading",
        "exact initial depth at every reading",
        "Wronskian divisibility agrees at every reading",
        "positive conductor cyclic minimum bound",
        "positive conductor affine block recurrence",
        "negative conductor suffix recurrence and cyclic normalization",
        "negative conductor direct Wronskian bound at every reading",
        "negative conductor signed carrier bound at every reading",
    ), True)
    counts = {r: 0 for r in range(1, 4)}
    signs = {1: 0, -1: 0}
    positive_divisible = 0
    for base in CIRCUITS:
        k, h = base
        n_power, t_power = 2 ** (k + h), 3**k
        d, b0 = n_power - t_power, n_power - 2**k
        slope = Fraction(t_power, n_power)
        choices = [c for c in CIRCUITS if c != base]
        for r in range(1, 4):
            for defects in product(choices, repeat=r):
                for runs in product(range(3), repeat=r):
                    if not sum(runs):
                        continue
                    counts[r] += 1
                    words = [circuit_word(c) + circuit_word(base) * run
                             for c, run in zip(defects, runs, strict=True)]
                    readings, wronskians, carriers = [], [], []
                    for i, defect in enumerate(defects):
                        word = sum(words[i:] + words[:i], [])
                        rho, conductor = carry(word)
                        ell = runs[i - 1]
                        block = word[:-ell * k] if ell else word
                        block_rho, block_d = carry(block)
                        wronskian = d * block_rho - (t_power - 2**k) * block_d
                        readings.append((rho, conductor))
                        wronskians.append(wronskian)
                        carriers.append(Fraction(d * (rho + conductor), conductor))
                        flags["nonzero Wronskians at every reading"] &= wronskian != 0
                        flags["literal composite transfer at every reading"] &= (
                            d * rho == (t_power - 2**k) * conductor
                            + t_power**ell * wronskian)
                        value = rho + conductor
                        depth = (value & -value).bit_length() - 1 if value else -1
                        flags["exact initial depth at every reading"] &= depth == defect[0]
                    delta = readings[0][1]
                    divisibilities = [w % delta == 0 for w in wronskians]
                    flags["Wronskian divisibility agrees at every reading"] &= (
                        len(set(divisibilities)) == 1)
                    if delta < 0:
                        continue
                    signs[1 if d > 0 else -1] += 1
                    positive_divisible += int(divisibilities[0])
                    total_a = sum(sum(word) for word in words)
                    width = Fraction(2**total_a, delta)
                    defect_slopes = [Fraction(3**ki, 2**(ki + hi)) for ki, hi in defects]
                    if d > 0:
                        flags["positive conductor cyclic minimum bound"] &= (
                            min(carriers) < r * width * n_power)
                        for i, (_, hi) in enumerate(defects):
                            q = defect_slopes[i] * slope**runs[i]
                            additive = (d * (1 - Fraction(1, 2**hi)) * slope**runs[i]
                                        + b0 * (1 - slope**runs[i]))
                            flags["positive conductor affine block recurrence"] &= (
                                carriers[(i + 1) % r] == q * carriers[i] + additive
                                and 0 < additive < b0)
                    else:
                        us = [defect_slopes[i] * slope**runs[i - 1] for i in range(r)]
                        fs = suffix_sums(us)
                        whole = Fraction(1)
                        for u in us:
                            whole *= u
                        flags["negative conductor suffix recurrence and cyclic normalization"] &= (
                            whole == 1 - 1 / width and min(fs) <= r
                            and all(fs[(i + 1) % r] == 1 + us[i] * fs[i] - whole
                                    for i in range(r)))
                        for i in range(r):
                            ell = runs[i - 1]
                            radius = width * t_power * fs[i]
                            flags["negative conductor direct Wronskian bound at every reading"] &= (
                                0 < Fraction(-wronskians[i], delta) < radius / n_power**ell)
                            flags["negative conductor signed carrier bound at every reading"] &= (
                                0 < -carriers[i] < radius * slope**ell)
    for label, passed in flags.items():
        checker.check("bounded-defect interface: " + label, passed)
    checker.check("bounded-defect box has 40, 640 and 8320 tuples", counts == {1: 40, 2: 640, 3: 8320})
    checker.check("both repeated-conductor signs occur at positive cells", all(signs.values()))
    checker.check("no positive-cell W-divisibility in this finite box", positive_divisible == 0)
    print(f"BOUNDED-DEFECT BOX: tuples by r={counts}; positive cells by sign={signs}; "
          f"positive W-divisibility instances={positive_divisible}")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    check_bounded_defects(checker)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
