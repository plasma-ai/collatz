"""Positive finite fixtures and controls for the written all-parameter proofs."""

from fractions import Fraction as Q
from itertools import product
from math import gcd

from util import affine, cylinder, require, walk


def two_depths():
    cases = []
    for depth in range(3, 10):
        m = depth - 2
        q = 3**m - 2**m
        modulus = q // gcd(q, 5)
        a = 32 - Q(5 * 3**m, q)
        require(17 <= a < 27 and a.denominator == modulus, "two-depth slope")
        histories = 0
        for ds in product((2, depth), repeat=6):
            word = "".join("1" * d + "0" for d in ds)
            n, binary = cylinder(word + "11")
            if modulus > 1:
                n += binary * ((-5 - n) * pow(binary, -1, modulus) % modulus)
            if n == 0:
                n += binary * modulus
            require((n + 5) % modulus == 0, "original-source guard")
            x = n
            anchors = []
            for d in ds:
                x = walk(x, "1" * d + "0")
                require((x + 5) % (36 * modulus) == 0, "integral guarded anchor")
                anchors.append((x + 5) // 36)
            ys = [a * v - 5 for v in anchors]
            require(all(y.denominator == 1 for y in ys), "integral outputs")
            r = ds[0] - 2
            z = (2**r * (ys[0] + 1) - 3**r) / 3**r
            require(z.denominator == 1 and 0 < z < n, "smaller positive original source")
            require(walk(int(z), "1" * r) == ys[0], "legal original-prefix pullback")
            for j, d in enumerate(ds[1:]):
                output = "110" if d == 2 else "0" + "1" * depth
                require(walk(int(ys[j]), output) == ys[j + 1], "literal output macro")
            require(z == (a * n + (a - 32) * (1 + 4 * Q(2, 3)**r)) / 32,
                    "closed original-source formula")
            require(a * Q(3**ds[0], 2 ** (ds[0] + 1)) * Q(2, 3)**r / 36 == a / 32,
                    "entry clock fully paid")
            histories += 1
        require(histories == 64, "all six-block histories")
        cases.append({"D": depth, "Q": modulus, "a": str(a), "histories": histories})
    n = 6071929883
    word = "110111110" * 4
    walk(n, word + "11")
    x = walk(n, "110")
    v = Q(x + 5, 36)
    y = Q(473, 19) * v - 5
    require((x, v, y) == (6830921119, 189747809, Q(89750713562, 19)),
            "uncovered nonintegral depth-five fixture")
    require(17 * 5 + 75 == 32 * 5 and 23 * 5 + 45 == 32 * 5,
            "minus-map cycle source is not decreased")
    f = lambda x: Q(17 * x - 95, 36)
    five = lambda x: Q(25 * x + 7, 8)
    require(f(five(0)) - five(f(0)) == Q(247, 48), "multiplier-five commutator")
    return {"cases": cases, "uncovered_source": n, "noninteger_output": str(y)}


def even_burst():
    alpha, bound = Q(17, 36), Q(10)
    b = 5 * (1 - alpha)
    e, j, k = 5, 23, 16
    delta = 9 * bound / 2 ** (e + 2)
    require(delta <= b / 2, "long even run reduces the negative offset")
    require(Q(9, 8)**j * Q(9, 2 ** (e + 2)) >= 1, "leading clock reserve")
    word = "110" * j + "11" + "0" * e + "110" * k
    n, _ = cylinder(word)
    endpoint = walk(n, word)
    coefficient = Q(1)
    minimum = coefficient
    for bit in word:
        coefficient *= Q(3, 2) if bit == "1" else Q(1, 2)
        minimum = min(minimum, coefficient)
    lower = Q(9, 8)**k * (b - delta) - b
    require(affine(word)[:2] == (124, 80) and minimum == 1, "noncontracting finite prefix")
    require(n == 779632606379075315767004202983751675
            and endpoint == 5418398089321898930865028938286982425,
            "exact positive source and endpoint")
    require(lower == Q(1638275545969605595, 162129586585337856) and lower > bound,
            "every matching-count output exceeds the offset bound")
    return {"source": n, "endpoint": endpoint, "word": word,
            "minimum_coefficient": str(minimum), "forced_offset": str(lower)}
