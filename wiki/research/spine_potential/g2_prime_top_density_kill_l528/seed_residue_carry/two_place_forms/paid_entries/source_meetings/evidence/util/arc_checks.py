"""Exact attacks on the arc dictionary, density quantifiers and carried rewrites.

Author checks, not independent verification or an infinite exclusion.
One process; expected runtime below 30 seconds, memory below 1 GiB.
"""

from exact_checks import require
from fractions import Fraction as F
from itertools import product
from math import gcd
import json


def need(condition, label):
    require(condition, label)


def affine(word, a=3, c=1):
    A, B, H = 1, 0, 1
    for bit in word:
        if bit == "1":
            A, B = a * A, a * B + c * H
        H *= 2
    return A, B, H


def literal(x, word, a=3, c=1):
    for bit in word:
        need(x > 0 and x % 2 == int(bit), "literal positive parity")
        x = (a * x + c) // 2 if x % 2 else x // 2
    return x


def least_y(es, p, q, coset):
    R = p - q
    mod = q ** len(es)
    B = R * sum(e * p ** (len(es) - i - 1) * q ** i for i, e in enumerate(es))
    y = (-B * pow(p ** len(es), -1, mod)) % mod
    if R > 1:
        y += ((coset - y) * pow(mod, -1, R) % R) * mod
    return y


out = {}

# N1's finite case analysis, with the excluded zero-error transitions visible.
edge_rows = []
for p, q in ((3, 2), (4, 3), (9, 8), (243, 128), (2187, 2048), (3125, 128)):
    edges = zeros = 0
    for delta in range(-2, 3):
        lo = max(F(-1, p), (F(delta) - F(q, p)) / p)
        hi = min(F(1, p), (F(delta) + F(q, p)) / p)
        if lo > hi:
            continue
        for e in (lo, hi, (lo + hi) / 2):
            f = (p * e - delta) / q
            need(abs(e) <= F(1, p) and abs(f) <= F(1, p), "arc test domain")
            need(abs(delta) <= 1, "arc only has three transition digits")
            if e == 0:
                need(delta == 0 and f == 0, "zero error is forward absorbing")
            if e == 0 or f == 0:
                zeros += 1
            else:
                need(delta == int(f < 0) - int(e < 0), "sign coboundary")
                edges += 1
    edge_rows.append(dict(p=p, q=q, nonzero_edges=edges, zero_edges=zeros))
out["arc_case_checks"] = edge_rows

# The exact dictionaries, including the two extra languages.
languages = (
    ("GE", 3, 243, 128, 36, 31, ("1110110", "1101110"), 106),
    ("E1", 3, 9, 8, 2, 1, ("110", "101"), 0),
    ("E2", 3, 2187, 2048, 128, 111, ("11110111000", "11110110100"), 0),
    ("GE_native_five", 5, 3125, 128, 100, 29, ("1110110", "1101110"), 880),
)
rows = []
for name, a, p, q, g, b, words, coset in languages:
    R = p - q
    data = [affine(w, a) for w in words]
    need(data[0][0] == data[1][0] == p, "same odd count")
    need(data[0][2] == data[1][2] == q, "same length")
    c0 = data[0][1]
    need(data[1][1] - c0 == g, "deposit gap")
    d, rem = divmod(R * b + c0, g)
    need(rem == 0 and d % R == coset, "normalization deposit and coset")
    checked = 0
    for es in product((0, 1), repeat=6):
        y = least_y(es, p, q, coset)
        while g * y <= c0:
            y += R * q ** len(es)
        need((g * y - c0) % R == 0, "ordinary source after normalization")
        x = (g * y - c0) // R
        ys = []
        for e in es:
            need(y % q == (-e) % q, "legal normalized residue")
            need((x - b) % g == 0, "head lattice")
            ys.append(y)
            yn, rem = divmod(p * y + R * e, q)
            need(rem == 0 and yn % R == coset, "exact normalized transition")
            xn = literal(x, words[e], a)
            need(R * xn + c0 == g * yn, "normalization intertwines literal path")
            x, y = xn, yn
            checked += 1
        for j in range(len(es) - 1):
            M = (ys[j] + es[j]) // q
            Mn = (ys[j + 1] + es[j + 1]) // q
            need(q * Mn - p * M == es[j + 1] - es[j], "integer sign recurrence")
    rows.append(dict(language=name, p=p, q=q, g=g, b=b, c0=c0, m_deposit=d,
                     y_coset=coset, checked_blocks=checked))
out["language_dictionaries"] = rows
out["GE_M_cosets"] = {str(e): ((106 + e) * pow(128, -1, 115)) % 115 for e in (0, 1)}
need(out["GE_M_cosets"] == {"0": 17, "1": 79}, "M-coordinate coset correction")

# q=2 is an actual all-integer recursion. The infinite assertion has a proof;
# these runs check both sign conventions and every residue choice literally.
q2_steps = 0
for p in (3, 5, 7, 9, 11, 13):
    for M0 in range(1, 40):
        for s0 in (-1, 1):
            M, s = M0, s0
            previous = None
            for _ in range(120):
                delta = s if M % 2 else 0
                Mn, rem = divmod(p * M + delta, 2)
                need(rem == 0 and Mn > 0, "q=2 continuation")
                if delta:
                    if previous is not None:
                        need(delta == -previous, "alternation")
                    previous, s = delta, -s
                M = Mn
                q2_steps += 1
out["q2_steps"] = q2_steps

# Direct construction in N3, not a breadth-first-search substitute for its proof.
# x is after an odd step, and literal verification keeps the original x fixed.
x, a, b = 18569, 4, 2
need(x % 3 == 2, "N3 endpoint is a unit")
density = []
tables = {}
for rho in range(2 ** a):
    z = rho
    u = ""
    for _ in range(a):
        u += str(z % 2)
        z = (3 * z + 1) // 2 if z % 2 else z // 2
    k = u.count("1") + 1
    _, c, _ = affine(u + "1")
    modulus = 3 ** (k + b)
    period = 2 * 3 ** (k + b - 1)
    if modulus not in tables:
        powers = {}
        z = 1
        for exponent in range(period):
            powers[z] = exponent
            z = 2 * z % modulus
        need(z == 1 and len(powers) == period, "primitive root finite check")
        tables[modulus] = powers
    for sigma in range(3 ** b):
        target = (c + 3 ** k * sigma) * pow((2 ** (a + 1) * x) % modulus, -1, modulus) % modulus
        e = tables[modulus][target]
        ys = []
        for extra in (0, period):
            ee = e + extra
            L = a + 1 + ee
            y, rem = divmod(2 ** L * x - c, 3 ** k)
            need(rem == 0 and y > 0, "N3 positive integer source")
            need(y % 2 ** a == rho and y % 3 ** b == sigma, "N3 target residues")
            need(literal(y, u + "1" + "0" * ee) == x, "N3 literal original endpoint")
            ys.append(y)
        need(ys[1] > ys[0], "distinct density sources")
        density.append(dict(rho=rho, sigma=sigma, e=e, period=period,
                            first_bits=ys[0].bit_length(), second_bits=ys[1].bit_length()))
out["N3_direct_construction"] = dict(classes=len(density), witnesses=2 * len(density),
                                      max_bits=max(row["second_bits"] for row in density))

# Preserve only the same incoming parity word: conjugate the known local splice.
# For every nonempty odd prefix, B is a ternary unit and the pullback fails
# integrality even before its binary cylinder is tested.
pullback = 0
for L in range(1, 10):
    for bits in product("01", repeat=L):
        word = "".join(bits)
        A, B, H = affine(word)
        if A == 1:
            continue
        need(B % 3 != 0, "last odd contribution is a ternary unit")
        need((217 * B + 441 * H) % 3 != 0, "known splice cannot keep the incoming word")
        pullback += 1
out["same_word_splice_guards"] = pullback

# A one-row integer transducer DOES have bounded arithmetic carry.
# This is not a bound on the width or on the all-time dynamical state.
p, q, R = 243, 128, 115
carry_set = {0, R}
while True:
    nxt = carry_set | {(p * digit + carry) // q for carry in carry_set for digit in range(q)}
    if nxt == carry_set:
        break
    carry_set = nxt
need(max(carry_set) <= p - 1, "one-row multiplication carries are bounded")
transducer_checks = 0
for y in range(1, 2 ** 18):
    if y % q not in (0, q - 1):
        continue
    e = int(y % q == q - 1)
    z, carry = y, R * e
    digits = []
    while z or carry:
        digit, z = z % q, z // q
        value = p * digit + carry
        digits.append(value % q)
        carry = value // q
        need(0 <= carry < p, "actual bounded carry")
    need(digits[0] == 0, "legal dropped low digit")
    yn = sum(d * q ** i for i, d in enumerate(digits[1:]))
    need(q * yn == p * y + R * e, "transducer computes whole exact transition")
    transducer_checks += 1
out["one_row_transducer"] = dict(carry_states=len(carry_set), maximum_carry=max(carry_set),
                                 checked_inputs=transducer_checks)

# First test of the simplest small-q digit Lyapunov repair. In base three,
# 10 -> 11 forces w_1<=0 and 20 -> 22 forces w_2<=0. Nonnegative digit
# weights can therefore only give the zero potential. This is not a barrier
# to longer-window or nonadditive potentials.
need((4*3)//3 == 4 and (4*6)//3 == 8, "small-q legal witness transitions")
out["A_4_3_digit_weight_obstruction"] = [
    {"source": 3, "target": 4, "base_three": "10 -> 11"},
    {"source": 6, "target": 8, "base_three": "20 -> 22"},
]

# Literal controls, with native multipliers and offsets.
controls = []
for n, word, c in ((1, "1", -1), (5, "110", -1),
                   (17, "11110111000", -1), (251, "1110110", -115),
                   (287, "1101110", -115)):
    need(literal(n, word, 3, c) == n, "signed positive cycle control")
    A, B, H = affine(word, 3, c)
    need(A * n + B == H * n, "signed affine closure")
    controls.append(dict(n=n, word=word, offset=c, native_price=str(F(A, H))))
out["signed_controls"] = controls
out["standing"] = "Finite exact author checks only; no infinite supplier or exclusion."
print(json.dumps(out, indent=2))
