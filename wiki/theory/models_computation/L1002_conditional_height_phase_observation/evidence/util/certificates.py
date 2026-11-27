"""Exact integer certificates for conditional height-fiber observation.

All probability counts, coefficients and edge identities are exact.
Complex averages at the end are diagnostics, not an infinite warrant.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product
import cmath
import math
import random


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(1, total - parts + 2):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


def numerator(word):
    height = sum(word)
    used = 0
    answer = 0
    for i, value in enumerate(word):
        used += value
        answer += 3**i * 2**(height - used)
    return answer


def bezout(exponents):
    """sum c_i 3**i 2**s_i=1, decreasing s ending at zero."""
    require(exponents[-1] == 0, "last exponent zero")
    residual = 1
    coefficients = []
    for exponent in exponents[:-1]:
        scale = 2**exponent
        residue = residual * pow(scale, -1, 3) % 3
        quotient = (residual - residue * scale) // (3 * scale)
        candidates = [residue + 3 * quotient, residue + 3 * (quotient + 1)]
        coefficient = min(candidates, key=lambda c: (abs(residual - c*scale), abs(c)))
        require((residual - coefficient*scale) % 3 == 0, "divisibility step")
        require(2 * abs(residual - coefficient*scale) <= 3 * scale,
                "nearest representative in a residue class")
        coefficients.append(coefficient)
        residual = (residual - coefficient*scale) // 3
    coefficients.append(residual)
    require(sum(c * 3**i * 2**s for i, (c, s) in
                enumerate(zip(coefficients, exponents))) == 1, "Bezout identity")
    return coefficients


@lru_cache(None)
def bounded_count(total, parts, ceiling):
    if parts == 0:
        return int(total == 0)
    if total < parts or total > ceiling * parts:
        return 0
    return sum(bounded_count(total - first, parts - 1, ceiling)
               for first in range(1, ceiling + 1))


def certificates():
    one_defect = []
    for m in (2, 4, 8, 16, 32, 64, 128, 256):
        coefficients = bezout([2*(m - 2 - i) for i in range(m - 1)])
        square_sum = sum(c*c for c in coefficients)
        require(max(map(abs, coefficients)) <= 3, "bounded one-defect coefficients")
        require(square_sum <= 9*(m - 1), "linear square cost")
        one_defect.append({"m": m, "square_sum": square_sum,
                           "coefficients": coefficients if m <= 16 else None,
                           "coefficient": str(Fraction(1, 2**(2*m+1)*m*square_sum))})

    arbitrary_checks = 0
    for length in range(1, 8):
        for gaps in product(range(1, 5), repeat=length):
            exponents = [sum(gaps[i:]) for i in range(length)] + [0]
            coefficients = bezout(exponents)
            require(max(map(abs, coefficients)) <= 2**max(2, max(gaps)),
                    "arbitrary-gap coefficient bound")
            arbitrary_checks += 1
    rng = random.Random(0)
    for m in (8, 16, 32, 64):
        ceiling = 2 * (m.bit_length() - 1)
        for _ in range(32):
            base = [rng.randint(1, ceiling) for _ in range(m - 1)] + [1]
            exponents = [sum(base[i+1:-1]) for i in range(m - 1)]
            coefficients = bezout(exponents)
            require(max(map(abs, coefficients)) <= 2**ceiling, "typical coefficient bound")
            values = []
            for i in range(m):
                word = list(base)
                word[i] += 1
                values.append(numerator(word))
            differences = [values[i+1] - values[i] for i in range(m - 1)]
            require(differences == [2 * 3**i * 2**s for i, s in enumerate(exponents)],
                    "height-fiber edge formula")
            require(sum(c*d for c, d in zip(coefficients, differences)) == 2,
                    "height-fiber unit observation")
            arbitrary_checks += 1

    fibers = []
    for m in (8, 16, 32, 64):
        ceiling = 2 * (m.bit_length() - 1)
        ratios = []
        for height in range(7*m//4, 9*m//4 + 1):
            full = math.comb(height - 1, m - 1)
            bases = bounded_count(height - 2, m - 1, ceiling)
            ratio = Fraction(bases, full)
            require(ratio >= Fraction(1, 16), "typical good-base mass")
            ratios.append(ratio)
        fibers.append({"m": m, "ceiling": ceiling, "heights": [7*m//4, 9*m//4],
                       "minimum_good_base_ratio": str(min(ratios)),
                       "proved_coefficient": str(Fraction(1, 64*m**6))})

    # A tree orbit is smaller than a full composition fiber. This exact
    # counterexample prevents transferring full-fiber coercivity back to it.
    tree_counter = []
    for word in compositions(4, 2):
        residues = [numerator(word) % 3, numerator(word[::-1]) % 3]
        require(residues[0] == residues[1], "each tree orbit has constant phase")
        tree_counter.append({"word": word, "residues_mod_3": residues})
    require(2 % 3 != 0, "observed unit phase is nontrivial")

    diagnostics = []
    for m, height in ((4, 8), (8, 14), (8, 16), (8, 18)):
        values = [numerator(word) for word in compositions(height, m)]
        modulus = 3**m
        for eta in (1, 2, 4, 5, 2**m, 2**(2*m)):
            inverse = pow(2**height, -1, modulus)
            mean = sum(cmath.exp(-2j*math.pi*((eta*inverse*v) % modulus)/modulus)
                       for v in values)/len(values)
            phase = cmath.exp(-2j*math.pi*((2*eta*inverse) % modulus)/modulus)
            loss = 1 - abs(mean)**2
            bound = abs(1 - phase)**2/(64*m**6) if m >= 8 else None
            if bound is not None:
                require(loss + 1e-12 >= bound, "finite complex diagnostic")
            diagnostics.append({"m": m, "height": height, "eta": eta,
                                "loss": loss, "proved_lower_bound": bound})

    restarts = []
    m = 8
    block_height = 2*m
    epsilon = Fraction(1, 2*(3**m + 2**(9*m//4)))
    lift = 3**m // 4
    lift += int(lift % 2 == 0)
    for n in (64, 128, 256, 512, 1024):
        modulus = 3**n
        next_modulus = 3**(n - m)
        depth = (next_modulus.bit_length() - 1) // 2
        initial_residue = 2**(block_height + depth) + lift*next_modulus
        require(Fraction(1, 5) < Fraction(initial_residue, modulus) < Fraction(3, 10),
                "first observed phase is white")
        require(initial_residue % 2 == 1, "pre-restart dyadic valuation zero")
        frequency = 2**(block_height - 1)*initial_residue % modulus
        require(frequency % 3 != 0, "one primitive frequency")
        quiet_count = 0
        for j in range(2, 3 + depth // block_height):
            conductor = n - m*(j - 1)
            exponent = depth - block_height*(j - 2)
            require(conductor > 0 and exponent >= 0, "admissible quiet interval")
            q = 3**conductor
            residue = frequency * pow(2**(j*block_height - 1), -1, q) % q
            require(residue == 2**exponent, "actual common-frequency restart")
            require(Fraction(residue, q) < epsilon, "all retained phases quiet")
            quiet_count += 1
        restarts.append({"n": n, "initial_valuation": 0, "restart_valuation": depth,
                         "quiet_blocks": quiet_count, "lift": lift,
                         "epsilon": str(epsilon),
                         "two_height_event_mass": str(Fraction(math.comb(15, 7), 2**16)**2)})

    return {"one_defect": one_defect, "exact_arbitrary_checks": arbitrary_checks,
                      "typical_fibers": fibers, "tree_counterexample": tree_counter,
                      "common_frequency_restarts": restarts,
                      "complex_diagnostics": diagnostics,
                      "scope": "Exact certificates and counts; complex values are diagnostic only."}
