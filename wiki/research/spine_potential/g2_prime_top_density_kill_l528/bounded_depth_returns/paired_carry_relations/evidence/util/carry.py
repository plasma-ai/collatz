"""Exact paired macro arithmetic and low-weight checks."""

from fractions import Fraction
from itertools import product
from math import comb, gcd

P, Q = 243, 128


def require(ok, label):
    if not ok:
        raise RuntimeError(label)


def valuation(n, prime=2):
    require(n != 0, "finite valuation")
    n = abs(n)
    result = 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def macro_prefix(bits, terminal=0):
    """Least positive lift realizing bits, with a legal next macro as well."""
    digits = list(bits) + [terminal]
    a, b, den = 1, 0, 1
    for bit in digits:
        a, b, den = P * a, P * b + den * (bit - 9), den * Q
    v0 = (-b * pow(a, -1, den)) % den
    if v0 == 0:
        v0 = den
    vals = [v0]
    literal = [36 * v0 - 5]
    for bit in digits:
        z = literal[-1] + 1
        for depth in ((3, 2) if bit == 0 else (2, 3)):
            require(valuation(z) == depth, "literal departing depth")
            x = z - 1
            for _ in range(depth):
                require(x % 2 == 1, "literal odd step")
                x = (3 * x + 1) // 2
            require(x % 2 == 0, "literal even step")
            x //= 2
            z = x + 1
        numerator = P * vals[-1] - 9 + bit
        require(numerator % Q == 0, "normalized integer transition")
        vals.append(numerator // Q)
        literal.append(z - 1)
        require(z == 36 * vals[-1] - 4, "full macro normalization")
    return vals, literal


def affine(bits):
    a, b, den = 1, 0, 1
    rows = [(a, b, den)]
    for bit in bits:
        a, b, den = P * a, P * b + den * (bit - 9), Q * den
        rows.append((a, b, den))
    return rows


def check():
    checks = 0
    for size in range(1, 8):
        for bits in product((0, 1), repeat=size):
            for terminal in (0, 1):
                vals, literal = macro_prefix(bits, terminal)
                rows = affine(list(bits) + [terminal])
                for value, (a, b, den) in zip(vals, rows):
                    require(a * vals[0] + b == den * value, "whole prefix retained")
                for j in range(len(bits) - 1):
                    filtered = P * vals[j] - (P + Q) * vals[j + 1] + Q * vals[j + 2]
                    require(filtered == bits[j + 1] - bits[j], "exact innovation filter")
                checks += 1

    bits = [0, 0, 1, 0, 1, 1, 0]
    vals, literal = macro_prefix(bits, 0)
    require(checks == 508, "all stated literal prefixes were checked")
    require(literal[0] == 498160349124328615, "stated high-weight escape source")
    coeff = [P, -(P + Q), Q]
    require(sum(coeff) == 0, "equal total weights")
    require(sum(c * v for c, v in zip(coeff, vals)) == 0, "initial zero relation")
    require(sum(c * v for c, v in zip(coeff, vals[1:])) == 1, "next carry escapes")
    require(sum(c * e for c, e in zip(coeff, bits)) == Q, "exact divisibility threshold")

    # Every filter is evaluated at the ORIGINAL v0. For the first nonzero
    # filter, all coefficient content is dyadic and consumes its precision.
    rows = affine(bits)
    filters = []
    for t in range(len(bits) - 1):
        den = Q ** (t + 2)
        aa = sum(coeff[i] * rows[t + i][0] * (den // rows[t + i][2]) for i in range(3))
        bb = sum(coeff[i] * rows[t + i][1] * (den // rows[t + i][2]) for i in range(3))
        require(aa == 0, "the filter cancels the entire seed coefficient")
        require(bb == den * (bits[t + 1] - bits[t]), "full prefix constant")
        if bb:
            content = gcd(aa, bb)
            lost = valuation(content)
            require(lost == 7 * (t + 2), "every precision bit is in the content")
            require(abs(bb // content) == 1, "primitive constant has height one")
            filters.append({"t": t, "raw_precision": 7 * (t + 2), "v2_content": lost,
                            "primitive_pair": [0, bb // content], "remaining_precision": 0})

    # Conditional consequence of low-weight propagation: every h-multiset
    # sum is distinct for an infinite positive normalized orbit, h<=127.
    # Search a finite range of the elementary counting consequence; this is
    # a finite seed floor, NOT an infinite-orbit exclusion or a global optimum.
    floors = []
    for h in (1, 2, 4, 8, 16, 32, 64, 127):
        best = (Fraction(0), 0)
        for m in range(2, 1025):
            bound = Fraction((comb(m + h - 1, h) - 1) * Q ** (m - 1),
                             h * (P ** (m - 1) - Q ** (m - 1)))
            if bound > best[0]:
                best = bound, m
        seed_floor = best[0].numerator // best[0].denominator + 1
        floors.append({"h": h, "m": best[1], "v0_min": seed_floor,
                       "floor_bits": seed_floor.bit_length()})

    bound = Fraction((comb(268, 127) - 1) * Q**141,
                     127 * (P**141 - Q**141))
    require(bound.numerator // bound.denominator + 1
            == 70393769113211895262619608856177380929,
            "exact stated h=127, m=142 seed floor")

    # The formal first test of the bounded-carry repair uses a genuine legal
    # pair-balanced tape, without assuming an integer infinite realizer.
    tm = [i.bit_count() % 2 for i in range(256)]
    v = Fraction(100)
    formal = [v]
    for bit in tm:
        v = (P * v - 9 + bit) / Q
        formal.append(v)
    carries = [P * formal[t] - (P + Q) * formal[t + 1] + Q * formal[t + 2]
               for t in range(len(tm) - 1)]
    require(set(carries) == {Fraction(-1), Fraction(0), Fraction(1)}, "bounded integer carries")
    require(all(carries[t] == tm[t + 1] - tm[t] for t in range(len(carries))), "literal formal innovations")
    require(all(formal[t + 1] > formal[t] for t in range(len(tm))), "positive real expansion")
    # Local + and - map controls, with no infinite quinary claim.
    x = 5
    minus = []
    for _ in range(3):
        minus.append(x)
        x = (3 * x - 1) // 2 if x % 2 else x // 2
    require(minus == [5, 7, 10] and x == 5, "signed cycle control")
    require(243 < 2 * 128 and 5 ** 5 > 2 * 128, "base-five abundance comparison fails")

    output = {"literal_prefixes": checks, "escape_bits": bits,
              "v_values": vals, "original_x_values": literal, "escape_coefficients": coeff,
              "positive_weight": P + Q, "initial_evaluation": 0, "shifted_evaluation": 1,
              "primitive_filters": filters, "conditional_multiset_floors": floors,
              "formal_carry_values": sorted(int(x) for x in set(carries)),
              "formal_steps": len(tm), "signed_cycle": minus,
              "standing": "author exact finite tests; no infinite integer realization or L528 proof"}
    return output
