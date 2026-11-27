"""Exact exponent precision, sparse bursts, paired returns and native controls."""

from fractions import Fraction
from .common import bind, require


def v2(n):
    require(n > 0, "n > 0")
    return (n & -n).bit_length() - 1


def T(n, a=3, c=1):
    return (a * n + c) // 2 if n & 1 else n // 2


def pi(n):
    require(n > 0 and n & 1, "n > 0 and n & 1")
    j = v2(n + 1)
    v = n + 1 >> j
    while v % 3 == 0:
        j += 1
        v //= 3
    return (j, v)


def rank(x):
    return (1 << x[0]) * x[1]


def Q(x):
    z = 3 ** x[0] * x[1] - 1
    return pi(z >> v2(z))


def replay(n, word, a=3, c=1):
    for bit in word:
        require(n % 2 == (bit == "O"), "n % 2 == (bit == 'O')")
        n = T(n, a, c)
    return n


def pair(X, Y, h, cap=10000):
    """First return to h=0 after an immediate negative excursion."""
    require(
        h == 0 and X < Y and (X % 2 == 0) and (Y % 2 == 1),
        "h == 0 and X < Y and (X % 2 == 0) and (Y % 2 == 1)",
    )
    rows = [(0, X, Y, h, str(Fraction(X) - Fraction(3) ** h * Y))]
    for t in range(1, cap + 1):
        ex, ey = (X % 2, Y % 2)
        h += ex - ey
        X, Y = (T(X), T(Y))
        rows.append((t, X, Y, h, str(Fraction(X) - Fraction(3) ** h * Y)))
        if h == 0:
            return rows
        if X == Y:
            return None
    return None


def shifted_fuel(B):
    z = abs(B + 5)
    if z == 0:
        return None
    ans = v2(z)
    while z % 3 == 0:
        z //= 3
        ans += 1
    return ans


def run(checker):
    bind(checker)
    out = {}
    for K in range(1, 15):
        M = 1 << K
        residues = {(pow(3, r, 4 * M) + 1) // 4 % M for r in range(1, M, 2)}
        require(residues == set(range(1, M, 2)), "residues == set(range(1, M, 2))")
    out["transversal_K_1_through_14"] = True
    for r in range(3, 200, 2):
        D = r.bit_length()
        x, y = (3**r - 1, 3 ** (r + (1 << D)) - 1)
        for _ in range(D + 2):
            require(x % 2 == y % 2, "x % 2 == y % 2")
            x, y = (T(x), T(y))
        require(x % 2 != y % 2, "x % 2 != y % 2")
    out["sibling_common_prefix_exact_D_plus_2"] = True
    for r in range(5, 202, 4):
        n = (3**r + 1) // 4
        require(
            n % 4 == 1 and T(T(n)) == (3 * n + 1) // 4 < n,
            "n % 4 == 1 and T(T(n)) == (3 * n + 1) // 4 < n",
        )
    out["r_1_mod_4_local_descent"] = True
    max_terms = 0
    burst_cases = 0
    sample_bursts = []
    for r in range(3, 1202, 2):
        n, D, poly = (2**r - 1, 0, {(0, r): 1})
        rows = []
        for b in range(1, 7):
            if n == 1:
                break
            k = v2(n + 1)
            top = 3**k * (n + 1 >> k) - 1
            ell = v2(top)
            shifted = {(a + k, z): c for (a, z), c in poly.items()}
            for z, c in [(D + k + ell, 1), (D + k, -1)]:
                shifted[0, z] = shifted.get((0, z), 0) + c
            poly = {key: c for key, c in shifted.items() if c}
            D += k + ell
            n = top >> ell
            numerator = sum((c * 3**a * 2**z for (a, z), c in poly.items()))
            require(numerator == (n + 1) * 2**D, "numerator == (n + 1) * 2 ** D")
            require(len(poly) <= 1 + 2 * b, "len(poly) <= 1 + 2 * b")
            rows.append((b, k, ell, len(poly)))
            max_terms = max(max_terms, len(poly))
            burst_cases += 1
        if r in (3, 19, 55, 101, 1201):
            sample_bursts.append((r, rows))
    out["burst_representation"] = {
        "cases": burst_cases,
        "max_terms": max_terms,
        "samples": sample_bursts,
    }
    block_cases = 0
    for X in range(1, 100):
        for Y in range(1, 100):
            for h in (-3, -1, 0, 2, 4):
                B = Fraction(X) - Fraction(3) ** h * Y
                if X % 2 == 1 and Y % 2 == 0:
                    r = min(v2(X + 1), v2(Y))
                    hn = h + r
                    Bn = (3**r * (B + 1) - 2**r) / 2**r
                elif X % 2 == 0 and Y % 2 == 1:
                    r = min(v2(X), v2(Y + 1))
                    hn = h - r
                    Bn = (B - Fraction(3) ** h) / 2**r + Fraction(3) ** hn
                else:
                    continue
                xx, yy = (X, Y)
                for _ in range(r):
                    xx, yy = (T(xx), T(yy))
                require(
                    Fraction(xx) == Fraction(3) ** hn * yy + Bn,
                    "Fraction(xx) == Fraction(3) ** hn * yy + Bn",
                )
                block_cases += 1
    out["opposite_block_cases"] = block_cases
    out["first_return_6_7"] = pair(6, 7, 0)
    returns = []
    growth = []
    for j in range(3, 81):
        for v in (1, 5, 7, 11, 13):
            H, R = (2**j * v - 1, 2**j * v)
            for d in range(1, j, 2):
                X, Y, h = (3**j * v - 1, 3 ** (j - d) * v - 1, d)
                pending = None
                for t in range(5000):
                    odd = X >> v2(X)
                    if rank(pi(odd)) < R:
                        break
                    if h == 0 and X < Y and (X % 2 == 0) and (Y % 2 == 1):
                        require(pending is None, "pending is None")
                        pending = (t, X, Y, X - Y)
                    ex, ey = (X % 2, Y % 2)
                    h += ex - ey
                    X, Y = (T(X), T(Y))
                    if rank(pi(X >> v2(X))) < R:
                        break
                    if pending is not None and h == 0:
                        rec = (j, v, d, pending, (t + 1, X, Y, X - Y))
                        returns.append(rec)
                        if abs(X - Y) >= abs(pending[3]):
                            growth.append(rec)
                        pending = None
                else:
                    raise AssertionError("pre-descent test did not complete")
    out["actual_prefix_returns"] = {
        "count": len(returns),
        "noncontracting": len(growth),
        "examples": growth[:8],
    }
    fuel_increases = [
        row
        for row in returns
        if shifted_fuel(row[3][3]) is not None
        and shifted_fuel(row[4][3]) is not None
        and (shifted_fuel(row[4][3]) > shifted_fuel(row[3][3]))
    ]
    out["shifted_fuel_failure"] = {
        "count": len(fuel_increases),
        "example": fuel_increases[0],
    }
    require(
        shifted_fuel(-21) == 4 and shifted_fuel(-23) == 3,
        "shifted_fuel(-21) == 4 and shifted_fuel(-23) == 3",
    )
    require(
        shifted_fuel(-3) == 1 and shifted_fuel(3) == 3,
        "shifted_fuel(-3) == 1 and shifted_fuel(3) == 3",
    )
    macro_cases = 0
    for r in range(1, 41):
        for u in range(2, 7):
            for v in range(u + 1, 9):
                X, Y = (8**r * u - 10, 8**r * v - 5)
                X0, Y0 = (X, Y)
                for _ in range(r):
                    X = replay(X, "EOO")
                    Y = replay(Y, "OOE")
                require(
                    (X, Y) == (9**r * u - 10, 9**r * v - 5),
                    "(X, Y) == (9 ** r * u - 10, 9 ** r * v - 5)",
                )
                require(abs(X - Y) > abs(X0 - Y0), "abs(X - Y) > abs(X0 - Y0)")
                macro_cases += 1
    out["growing_return_macro_cases"] = macro_cases
    H, companion = (2**26 * 11 - 1, (2**26 * 11 - 6) // 2)
    require(companion == (H - 5) // 2, "companion == (H - 5) // 2")
    xx, yy = (H, companion)
    for _ in range(39):
        xx = T(xx)
    for _ in range(38):
        yy = T(yy)
    require(
        (xx, yy) == (2488186288742, 2488186288763),
        "(xx, yy) == (2488186288742, 2488186288763)",
    )
    xx, yy = (replay(xx, "EOO"), replay(yy, "OOE"))
    require(
        (xx, yy) == (2799209574836, 2799209574859),
        "(xx, yy) == (2799209574836, 2799209574859)",
    )
    out["original_growing_return"] = {
        "source": H,
        "companion": companion,
        "entry_clocks": [39, 38],
        "return_clocks": [42, 41],
    }
    for j, v, end in ((26, 11, 42), (13, 13, 47), (15, 1, 35)):
        R = 2**j * v
        n = R - 1
        for clock in range(end + 1):
            require(rank(pi(n >> v2(n))) >= R, "rank(pi(n >> v2(n))) >= R")
            n = T(n)
    out["three_witnesses_strictly_before_original_payment"] = True
    ray = []
    for alpha in (Fraction(1, 2), Fraction(3, 4), Fraction(7, 8)):
        b = Fraction(0)
        for n in range(1, 101):
            previous = b
            b = Fraction(1, 2**n) + alpha * b
            require(alpha * previous < b, "alpha * previous < b")
        ray.append((str(alpha), str(b)))
    require(
        sum((Fraction(1, 2**k) for k in range(1, 101))) > Fraction(999, 1000),
        "sum((Fraction(1, 2 ** k) for k in range(1, 101))) > Fraction(999, 1000)",
    )
    out["discounted_ray_controls"] = ray
    W = "OOOOOEOOEEOOEOOOOOEOOOOEOEOOEOOEOEEOOOOOEEOOOOEEEEEOOOEE"
    DD, NN = (3**33, 31225341618187427)
    shadow = Fraction(-7)
    for bit in reversed(W):
        shadow = 2 * shadow if bit == "E" else (2 * shadow - 1) / 3
    require(
        shadow == Fraction(-NN, DD) and len(W) == 56 and (W.count("O") == 36),
        "shadow == Fraction(-NN, DD) and len(W) == 56 and (W.count('O') == 36)",
    )
    require(
        replay(1203195, "OOEO") == replay(974751, W) == 2030393,
        "replay(1203195, 'OOEO') == replay(974751, W) == 2030393",
    )
    primitive_cases = []
    for l in (*range(1, 33), 50, 100):
        B = 3 * l + 1
        C0 = NN * pow(pow(2, B + 52, DD), -1, DD) % DD
        if C0 % 2 == 0:
            C0 += DD
        for z in range(3):
            C = C0 + 2 * DD * z
            n = 2**B * C - 5
            p = (2 ** (B + 52) * C - NN) // DD
            require(
                n > 0 and p > 0 and (n % 3 == 0), "n > 0 and p > 0 and (n % 3 == 0)"
            )
            require(
                replay(n, "OOEO") == replay(p, W), "replay(n, 'OOEO') == replay(p, W)"
            )
            require(9 * rank(pi(p)) < 8 * (n + 1), "9 * rank(pi(p)) < 8 * (n + 1)")
            if l >= 2:
                xx = pi(p)
                for _ in range(12):
                    xx = Q(xx)
                require(xx == Q(pi(n)), "xx == Q(pi(n))")
            primitive_cases.append((l, z))
    out["primitive_fractional_family"] = {
        "cases": len(primitive_cases),
        "witness": [1203195, 974751],
    }
    for a, c, starts in ((3, -1, (5, 17, 41)), (5, 1, (13, 17, 27))):
        for start in starts:
            z = T(start, a, c)
            period = 1
            while z != start and period < 200:
                z = T(z, a, c)
                period += 1
            require(z == start, "z == start")
        require(
            1203195 % 8 == 3 and T(1203195, a, c) % 2 == 0,
            "1203195 % 8 == 3 and T(1203195, a, c) % 2 == 0",
        )
    out["native_controls_retained"] = True
    require(burst_cases == 3597 and max_terms == 13, "sparse burst panel domain")
    require(block_cases == 24500, "opposite-parity panel domain")
    require(
        len(returns) == 831 and len(growth) == 170, "strict prepayment return census"
    )
    require(
        len(fuel_increases) == 150 and macro_cases == 800,
        "fuel and growing macro census",
    )
    return out
