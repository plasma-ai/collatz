#!/usr/bin/env python3
"""Independent cylinder, deposit, pair-balance and twin finite checks.

Inverse affine branch composition supplies the independent seed route.
Stdlib only, exact arithmetic. Run with python -I check_seed.py.
"""
from __future__ import annotations

from fractions import Fraction as F
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path[:] = [p for p in sys.path if p and Path(p).resolve() != Path.cwd()]


def require(ok, name):
    if not ok:
        raise ArithmeticError(name)


def v2(n):
    require(n != 0, "valuation of zero")
    return (n & -n).bit_length() - 1


def reverse_affine(word, sign=1):
    slope, offset = F(1), F(0)
    for bit in reversed(word):
        divisor = 3 if bit else 1
        slope = 2 * slope / divisor
        offset = (2 * offset - sign * bit) / divisor
    return slope, offset


def mod_fraction(x, bits):
    modulus = 1 << bits
    require(x.denominator % 2 == 1, "nonunit denominator")
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def cylinder(word, bits=None, sign=1):
    if bits is None:
        bits = len(word)
    require(len(word) >= bits, "short parity input")
    _, offset = reverse_affine(word[:bits], sign)
    return mod_fraction(offset, bits)


def parity(depths):
    return [b for d in depths for b in [1] * d + [0]]


def balanced(xi, D=2, m=1):
    return [D + m * b for x in xi for b in (x, 1 - x)]


def deposit(depths, bits, shift=0):
    modulus = 1 << bits
    N = D = 0
    value = -1
    for d in depths:
        D += d
        if N + d + shift < bits:
            value -= (1 << (N + d + shift)) * pow(3, -D, modulus)
        N += d + 1
    return value % modulus


def series(xi, bits, numerator=128, denominator=243):
    modulus = 1 << bits
    alpha = numerator * pow(denominator, -1, modulus) % modulus
    # Reverse Horner, unlike the supplied forward accumulation.
    required = (bits + v2(numerator) - 1) // v2(numerator)
    require(len(xi) >= required, "short series input")
    out = 0
    for bit in reversed(xi[:required]):
        out = (1 - 2 * bit + alpha * out) % modulus
    return out


def closed(xi, bits, D=2, m=1):
    x, c = F(2 ** (D + 1), 3 ** D), F(2, 3) ** m
    alpha = c * x * x
    constant = -1 - F(2, 3) ** D * ((1 + c) / 2 + c * x) / (1 - alpha)
    coefficient = -F(2, 3) ** D * (1 - c) / 2
    return (mod_fraction(constant, bits)
            + mod_fraction(coefficient, bits)
            * series(xi, bits, alpha.numerator, alpha.denominator)) % (1 << bits)


def simulate(n, word, sign=1):
    x = n
    for b in word:
        require(x % 2 == b, "parity inversion failed")
        x = (3 * x + sign) // 2 if b else x // 2
    return x


def pf(n):
    n += 1
    return int((n // (n & -n)) % 4 == 3)


def sample_words():
    state = 138003
    words = [
        [i.bit_count() % 2 for i in range(700)],
        [1 - i.bit_count() % 2 for i in range(700)],
        [pf(i) for i in range(700)],
        [0] * 700, [1] * 700, [i % 2 for i in range(700)],
    ]
    for _ in range(8):
        word = []
        for _ in range(700):
            state = (6364136223846793005 * state + 1442695040888963407) % (1 << 64)
            word.append(state >> 63)
        words.append(word)
    general = []
    for D, m in ((3, 1), (2, 2), (4, 3)):
        random_word = []
        for _ in range(900):
            state = (6364136223846793005 * state + 1442695040888963407) % (1 << 64)
            random_word.append(state >> 63)
        general.append((D, m, [pf(i) for i in range(900)], random_word))
    return words, general


def main():
    folding = [0]
    while len(folding) < 1 << 17:
        folding = folding + [0] + [1 - b for b in reversed(folding)]
    require(folding[:1 << 17] == [pf(i) for i in range(1 << 17)],
            "paperfolding fold/valuation convention")
    tm = [i.bit_count() % 2 for i in range(1 << 16)]
    require(tm == [b for x in tm[:1 << 15] for b in (x, 1 - x)],
            "Thue-Morse morphism convention")
    prefixes = 0
    for mask in range(256):
        depths = [2 + ((mask >> j) & 1) for j in range(8)]
        word = parity(depths)
        residues = [0]
        endpoints = [0]
        for N in range(1, len(word) + 1):
            residue = cylinder(word, N)
            endpoint = simulate(residue, word[:N])
            b = (residue - residues[-1]) >> (N - 1)
            require(b in (0, 1), "prefix compatibility")
            omega, old_y = word[N - 1], endpoints[-1]
            require(b == (old_y + omega) % 2, "I.2 bit")
            require(2 * endpoint == 3 ** omega * old_y + omega
                    + 3 ** sum(word[:N]) * b, "I.2 endpoint")
            residues.append(residue)
            endpoints.append(endpoint)
            prefixes += 1
        require(residues[-1] == deposit(depths, len(word)), "I.1 finite cylinder")
        N = D = 0
        for d in depths:
            modulus = 1 << (d + 1)
            H = pow(3, -D, modulus) * ((1 << d) - endpoints[N] - 1) % modulus
            require(residues[N + d + 1] == residues[N] + (H << N), "I.3 packet")
            N += d + 1
            D += d
    words, general = sample_words()
    for xi in words:
        depths = balanced(xi)
        for bits in (96, 288, 576):
            actual = cylinder(parity(depths), bits)
            require(actual == deposit(depths, bits) == closed(xi, bits), "U three routes")
    for D, m, folding, random_word in general:
        for xi in (folding, random_word):
            depths = balanced(xi, D, m)
            require(cylinder(parity(depths), 240) == deposit(depths, 240)
                    == closed(xi, 240, D, m), "general pair identity")
    controls = []
    for xi, expected in (([0] * 700, F(-287, 115)), ([1] * 700, F(-251, 115))):
        period = parity(balanced(xi[:1]))
        A, B = reverse_affine(period)
        require(B / (1 - A) == expected, "periodic pair fixed point")
        require(closed(xi, 288) == mod_fraction(expected, 288), "rational U")
    A, B = reverse_affine([1, 1, 0])
    require(B / (1 - A) == -5, "plus zero code")
    A, B = reverse_affine([1, 1, 0], -1)
    require(B / (1 - A) == 5 and simulate(5, [1, 1, 0], -1) == 5, "inhabited twin")
    xi = [pf(i) for i in range(700)]
    good = cylinder(parity(balanced(xi)), 288)
    require(deposit(balanced(xi), 288, -1) != good, "deposit shift mutation")
    controls.append("deposit shift")
    doubled = [2 + b for x in xi for b in (x, x)]
    require(cylinder(parity(doubled), 288) != closed(xi, 288), "pair mutation")
    controls.append("pair doubling")
    wrong = (mod_fraction(F(-269, 115), 288)
             - mod_fraction(F(2, 27), 288) * series(xi, 288, 64, 243)) % (1 << 288)
    require(wrong != good, "alpha mutation")
    controls.append("alpha")
    require((good + 1) % (1 << 288) != closed(xi, 288), "coordinate mutation")
    controls.append("seed coordinate")
    for n0 in (0, 3, 17):
        bits = 7 * n0 + 60
        other = xi[:]
        other[n0] ^= 1
        difference = (cylinder(parity(balanced(xi)), bits)
                      - cylinder(parity(balanced(other)), bits)) % (1 << bits)
        require(v2(difference) == 2 + 7 * n0, "injectivity valuation")
    other = xi[:3] + [1 - b for b in xi[3:]]
    require(v2((closed(xi, 120) - closed(other, 120)) % (1 << 120)) == 23,
            "dense disagreement valuation")
    # A finite actual integer orbit, with deterministic next block depths.
    is_power = lambda j: int(j > 0 and j & (j - 1) == 0)
    depths = [2 + is_power(j) for j in range(160)]
    word = parity(depths)
    n = cylinder(word)
    x = n
    for j, d in enumerate(depths):
        z = x + 1
        require(v2(z) == d, "actual block depth")
        actual_next = simulate(x, [1] * d + [0]) + 1
        require((3 ** d * z + 2 ** d) == 2 ** (d + 1) * actual_next, "block map")
        require(actual_next > z, "positive block growth")
        if j + 1 < len(depths):
            require(v2(3 ** d * (z >> d) + 1) - 1 == depths[j + 1], "I.4")
        require(3 ** d * z != 2 ** (d + 1) * actual_next, "deleted deposit mutation")
        x = actual_next - 1
    powers = [2 + is_power(j) for j in range(128)]
    powers_word = parity(powers)
    residue = cylinder(powers_word)
    require(residue == deposit(powers, len(powers_word)), "powers deposit")
    N = 0
    site_bits = []
    for d in powers:
        site_bits.append((residue >> (N + d)) & 1)
        N += d + 1
    require(site_bits.count(0) == 66 and site_bits.count(1) == 62, "deposit-site bits")
    require(sum((residue >> t) & 1 for t in range(32, N)) == 162, "powers high bits")
    zero = cylinder([1, 1, 0] * 100)
    require(zero == (1 << 300) - 5
            and sum((zero >> t) & 1 for t in range(32, 300)) == 268, "zero high bits")
    period = parity([2, 3, 2])
    A, B = reverse_affine(period)
    require(B / (1 - A) == F(-3223, 1163), "genre rational fixed point")
    for K in range(1, 41):
        for J in (0, 1, 7, 31, 127):
            p = 1 << max(K, J).bit_length()
            require(p > max(K, J) and is_power(p) == 1 and is_power(p + K) == 0,
                    "nonperiodicity witness")
    for m in range(4, 13):
        j, r = 2 ** m + 1, 2 ** m - 1
        D = 2 * j + m + 1
        require(all(not is_power(k) for k in range(j, j + r)), "zero window")
        require(2 ** (3 * r - m + D) > 3 ** D and 15 * r - 3 * D > 5 * m,
                "exact Horn-A finite margin")
    require(prefixes == 7168, "prefix coverage")
    print(json.dumps(dict(seed="pass", exhaustive_codes=256, prefixes=prefixes,
                          paperfolding_letters=1 << 17, thue_morse_letters=1 << 16,
                          U_words=len(words), U_precisions=[96, 288, 576],
                          general_cases=6, actual_blocks=160,
                          actual_parity_steps=len(word), actual_seed_bits=n.bit_length(),
                          actual_endpoint_bits=x.bit_length(), negative_controls=controls), indent=2))


if __name__ == "__main__":
    main()
