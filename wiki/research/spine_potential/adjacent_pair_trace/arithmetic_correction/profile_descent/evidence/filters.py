"""Independent-bit phase certificate for the stated finite filter language."""

from fractions import Fraction as Q
from math import gcd

from util import affine, evaluate, require, walk


def run():
    a = [int(bit) for bit in "0101010" + "1101010100101010"]
    b = [int(bit) for bit in "1101010100101010" + "0101010"]
    f = [-1, 0, -1, 0, 1, 1, 1, 1, -1]
    length = len(a)
    require(length == len(b) == 23 and a != b, "distinct equal-length blocks")
    d = [y - x for x, y in zip(a, b)]
    phases = []
    for phase in range(length):
        base = sum(c * a[(phase + i) % length] for i, c in enumerate(f))
        response = {}
        for i, c in enumerate(f):
            block, index = divmod(phase + i, length)
            response[block] = response.get(block, 0) + c * d[index]
        lo = base + sum(min(0, v) for v in response.values())
        hi = base + sum(max(0, v) for v in response.values())
        require(0 <= lo <= hi <= 1, "complete independent-bit phase range")
        require(sum(abs(v) for v in response.values()) <= 1, "phase variation budget")
        phases.append({"phase": phase, "base": base, "response": response, "range": [lo, hi]})
    reversed_difference = list(reversed(d))
    product = [0] * (len(f) + length - 1)
    for i, coefficient in enumerate(f):
        for j, other in enumerate(reversed_difference):
            product[i + j] += coefficient * other
    require({i: c for i, c in enumerate(reversed_difference) if c} == {14: -1, 22: 1},
            "reversed block difference")
    require(sum(bool(c) for c in product) == 12 and max(map(abs, product)) == 1,
            "sparse signed-unit product")
    r = Q(243, 128)
    rho = evaluate(f, r)
    require(sum(f) == 1 and rho == Q(804341908383071, 2**56), "exact filter scale")
    require(0 < rho < 1 and rho.numerator > 1 and gcd(rho.numerator, 6) == 1,
            "strict contraction outside the two-three units")
    tape = a * 4
    first = [sum(c * tape[t + i] for i, c in enumerate(f))
             for t in range(len(tape) - len(f) + 1)]
    require(set(first) <= {0, 1}, "first output is binary")
    second_at_one = sum(c * first[1 + i] for i, c in enumerate(f))
    require(second_at_one == -1, "automatic repeated filtering is false")
    for epsilon, word in enumerate(("1110110", "1101110")):
        require(affine(word) == (7, 5, 251 + 36 * epsilon), "literal macro deposits")
        residues = [v for v in range(1, 129) if (243 * v - 9 + epsilon) % 128 == 0]
        require(len(residues) == 1, "complete binary macro guard")
        v = residues[0]
        require(walk(36 * v - 5, word) == 36 * ((243 * v - 9 + epsilon) // 128) - 5,
                "guarded macro is an actual positive word")
    require(evaluate(f, Q(3125, 128)) < 0, "multiplier-five positivity fails")
    for power in range(1, 9):
        require((2 - r)**power == Q(13, 128)**power > 0, "singleton-language control")
    return {"phases": phases, "filter": f, "rho": str(rho),
            "sparse_product": product, "second_filter_defect": second_at_one}
