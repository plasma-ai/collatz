"""Small exact tests for phase normalization and count-changing repairs."""

from fractions import Fraction as F

from closure_calculus import require, numerator, literal, macro_orbit


def affine(bits):
    n, k, a = numerator(bits)
    return F(3**k, 2**a), F(n, 2**a)


def compose(f, g):
    return f[0] * g[0], f[0] * g[1] + f[1]


def inverse(f):
    return 1 / f[0], -f[1] / f[0]


def phase_normalizations():
    checked = 0
    for length in range(1, 9):
        for value in range(2**length):
            word = format(value, f"0{length}b")
            f = affine(word)
            require(compose(f, inverse(f)) == (F(1), F(0)), "forward phase")
            require(compose(inverse(f), f) == (F(1), F(0)), "reverse phase")
            checked += 1
    require(compose(affine("0"), (F(2), F(0))) == (F(1), F(0)), "reverse even")
    require(compose(affine("1"), (F(2, 3), F(-1, 3))) == (F(1), F(0)), "reverse odd")
    return checked


def ordinary_escape_prefix():
    # Finite-anchor example from the shared calculus, padded by Z's to positive counts.
    word = "11" + "10" + "11" + "10" + "11" + "10" * 20
    n, k, a = numerator(word)
    residue = (-n * pow(3**k, -1, 2**a)) % 2**a
    start = residue + 2**a * 10**6
    x = start
    minimum = x
    for bit in word:
        require(x % 2 == int(bit), "ordinary escape factor parity")
        x = (3 * x + 1) // 2 if bit == "1" else x // 2
        minimum = min(minimum, x)
    require(2**a > 3**k and minimum > 10**6, "positive high prefix")
    require(x != start, "unexpected cycle")
    return {"bits": word, "K": k, "A": a, "residue": residue,
            "start": start, "end": x, "minimum": minimum}


def minimum_period_cell():
    power = 1
    smallest_ratio = None
    for k in range(1, 16384):
        power *= 3
        a = power.bit_length()
        delta = 2**a - power
        require(3 * delta > k, "finite minimum/word length bound")
        ratio = F(3 * delta, k)
        if smallest_ratio is None or ratio < smallest_ratio[1]:
            smallest_ratio = (k, ratio)
    require(F(3, 2) * 16384 > 18433 + 6 * 14, "analytic threshold")
    return {"K_checked": [1, 16383], "least_3Delta_over_K":
            [smallest_ratio[0], str(smallest_ratio[1])]}


def added_divisions():
    checked = 0
    for w in ("AB", "AABABB", "AABBAABAB", "AABABAB"):
        vals, n, k, a, delta = macro_orbit(w)
        if delta <= 0:
            continue
        for d in range(1, 33):
            target_n, target_k, target_a = numerator(literal(w) + "0" * d)
            target_delta = 2**target_a - 3**target_k
            require(target_n == n and target_k == k, "zero insertion identity")
            ratio = F(delta, target_delta)
            require(ratio.denominator > 2**a, "integer transfer denominator")
            require(F(target_n, target_delta) == (4 * vals[0] - 5) * ratio,
                    "target point scaling")
            checked += 1
    # The complement lift of the known positive edge 4 -> 2 is 1/3 -> 1.
    # Its extension through 3 -> 5 -> 8 -> 4 gives -4/9 at source 3.
    complement = {2: F(1), 4: F(1, 3), 8: F(-1, 9), 5: F(-2, 9), 3: F(-4, 9)}
    for x, nx in ((3, 5), (5, 8), (8, 4), (4, 2)):
        f = 1 - x % 2
        y, yn = complement[x], complement[nx]
        require((3**f * y + f) / 2 == yn, "complement local row")
    return {"zero_insertion_examples": checked,
            "positive_integer_complement_values": {str(k): str(v) for k, v in complement.items()}}
