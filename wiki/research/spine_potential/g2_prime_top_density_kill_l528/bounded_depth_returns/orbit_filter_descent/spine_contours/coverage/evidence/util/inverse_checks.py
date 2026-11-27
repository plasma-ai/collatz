"""Exact attack checks for residue coverage, excursion holes and proper orders."""

from fractions import Fraction
from math import gcd

from .inverse_cover import cover, v3


def top_core(U, D, h):
    R = 2 ** (D - h + 1) * 3**h * U - 1
    b = v3(R)
    return (R // 3**b, b)


def residue_brute(D, K, r):
    """Independent literal search on one residue; no symbolic splitting.

    At a state the coefficient is 2^a*3^s.  Source precision K knows
    v3 of the next port exactly iff b < K+s+h.  A final contraction
    needs only the threshold b_needed <= K+s+h.
    """
    U = r if r & 1 else r + 3**K
    if U == 1:
        U += 2 * 3**K
    amax = (3**K).bit_length() - 1
    todo = [(U, D, 0, 0)]
    seen = set()
    while todo:
        W, E, a, s = todo.pop()
        state = (W, E, a, s)
        if state in seen:
            continue
        seen.add(state)
        for h in range(E + 1):
            aa = a + E - h + 1
            if aa > amax:
                continue
            V, b = top_core(W, E, h)
            ss = s + h - b
            factor = Fraction(2**aa) * Fraction(3) ** ss
            if factor < 1:
                needed = 0
                while Fraction(2**aa) * Fraction(3) ** (s + h - needed) >= 1:
                    needed += 1
                if needed <= K + s + h:
                    if not V < U:
                        raise RuntimeError("V < U")
                    return True
            elif b < K + s + h:
                todo.append((V, b, aa, ss))
    return False


def cover_crosscheck():
    rows = []
    for K in range(1, 7):
        for D in range(1, 5):
            result = cover(D, K)
            represented = set()
            for r, k, _ in result["witnesses"]:
                represented.update(range(r, 3**K, 3**k))
            brute = {r for r in range(1, 3**K) if r % 3 and residue_brute(D, K, r)}
            if not brute == represented:
                raise RuntimeError((D, K, brute ^ represented))
            rows.append({"D": D, "K": K, "covered": len(brute)})
    return rows


def excursion_hole(D, lam):
    """All leading-coefficient paths at core 1 up to L=2*lambda.

    Every retained and boundary valuation is fixed on U=1 mod 3^K.
    At such a source, all retained cores are rho*(U-1)+W>=U.
    Each boundary rho>2*lambda has core>lambda*U for U>=2.
    """
    L = 2 * lam
    todo = [(1, D, Fraction(1))]
    seen = set()
    boundary = []
    precision = 1
    while todo:
        W, E, rho = todo.pop()
        if (W, E, rho) in seen:
            continue
        seen.add((W, E, rho))
        if not 1 <= W <= rho <= L:
            raise RuntimeError("1 <= W <= rho <= L")
        num, den = (rho.numerator, rho.denominator)
        s = v3(num) - v3(den)
        for h in range(E + 1):
            V, b = top_core(W, E, h)
            newrho = rho * Fraction(2 ** (E - h + 1)) * Fraction(3) ** (h - b)
            precision = max(precision, b - s - h + 1)
            if newrho <= L:
                todo.append((V, b, newrho))
            else:
                boundary.append((V, b, newrho))
        if not len(seen) < 1000000:
            raise RuntimeError("len(seen) < 1000000")
    M = 3**precision
    U = 1 + 2 * M
    for W, E, rho in seen:
        actual = rho * (U - 1) + W
        if not (actual.denominator == 1 and actual >= U):
            raise RuntimeError("actual.denominator == 1 and actual >= U")
        for h in range(E + 1):
            V, b = top_core(W, E, h)
            actualV, actualb = top_core(int(actual), E, h)
            newrho = rho * Fraction(2 ** (E - h + 1)) * Fraction(3) ** (h - b)
            if not actualb == b:
                raise RuntimeError("actualb == b")
            if not actualV == newrho * (U - 1) + V:
                raise RuntimeError("actualV == newrho * (U - 1) + V")
            if newrho > L and not actualV > lam * U:
                raise RuntimeError("actualV > lam * U")
    return {
        "D": D,
        "lambda_": lam,
        "precision": precision,
        "states": len(seen),
        "boundary_edges": len(boundary),
        "example_core": U,
    }


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def psi(x):
    u = x + 1
    a = (u & -u).bit_length() - 1
    u >>= a
    b = v3(u)
    return (u // 3**b, a + b)


def proper_minima(p, bound):
    roots = []
    d = 1
    while 2**d <= bound:
        u = 1
        while 2**d * u**p <= bound:
            if u % 3:
                roots.append((2**d * u**p, u, d))
            u += 2
        d += 1
    roots.sort()
    seen = set()
    minimal = []
    for price, u, d in roots:
        if (u, d) not in seen:
            minimal.append({"price": price, "U": u, "D": d, "n": 2**d * u - 1})
        x = 2**d * u - 1
        orbit = set()
        while x not in orbit:
            orbit.add(x)
            seen.add(psi(x))
            x = T(x)
            if not len(orbit) < 100000:
                raise RuntimeError("len(orbit) < 100000")
        if not x in (1, 2):
            raise RuntimeError("x in (1, 2)")
    return {"p": p, "bound": bound, "roots": len(roots), "inverse_minima": minimal}


def additive_example():
    """Look for payment with leading coefficient above one (finite test)."""
    for U in range(5, 80, 2):
        if U % 3 == 0:
            continue
        for D in range(1, 5):
            todo = [(U, D, Fraction(1), ())]
            seen = set()
            while todo:
                W, E, rho, path = todo.pop()
                if W < U and rho > 1:
                    return {
                        "U": U,
                        "D": D,
                        "endpoint": (W, E),
                        "rho": str(rho),
                        "path": path,
                    }
                if len(path) >= 8 or (W, E, rho) in seen:
                    continue
                seen.add((W, E, rho))
                for h in range(E + 1):
                    V, b = top_core(W, E, h)
                    if V > 10000 * U:
                        continue
                    rr = rho * Fraction(2 ** (E - h + 1)) * Fraction(3) ** (h - b)
                    todo.append((V, b, rr, path + ((h, b),)))
    return None


def join_peak():
    """Exact affine upper bounds for EVERY k>=0 in the five/thirty family."""
    rows = []
    peak0, peak_slope = (133546685, 6973568802)
    for name, z0, slope, L in [
        ("n", 26379591, 1377495072, 5),
        ("m", 20562591, 1073741824, 30),
    ]:
        z1 = z0 + slope
        for j in range(L + 1):
            if j < L and not z0 % 2 == z1 % 2:
                raise RuntimeError("z0 % 2 == z1 % 2")
            common = gcd(z0 + 1, z1 - z0)
            a = (common & -common).bit_length() - 1
            b = v3(common)
            q = 2**a * 3**b
            c0, c1 = ((z0 + 1) // q, (z1 - z0) // q)
            if not (c0 <= peak0 and c1 <= peak_slope):
                raise RuntimeError("c0 <= peak0 and c1 <= peak_slope")
            rows.append(
                {
                    "source": name,
                    "t": j,
                    "smooth_divisor": q,
                    "core_upper_constant": c0,
                    "core_upper_slope": c1,
                }
            )
            if name == "m" and j == 29:
                if not (q == 1 and (c0, c1) == (peak0, peak_slope)):
                    raise RuntimeError("q == 1 and (c0, c1) == (peak0, peak_slope)")
                if not ((z0 + 1) % 2 and (z0 + 1) % 3 and ((z1 - z0) % 2 == 0)):
                    raise RuntimeError(
                        "(z0 + 1) % 2 and (z0 + 1) % 3 and ((z1 - z0) % 2 == 0)"
                    )
                if not (z1 - z0) % 3 == 0:
                    raise RuntimeError("(z1 - z0) % 3 == 0")
            z0, z1 = (T(z0), T(z1))
    return {"peak": "(81*U+1)/2", "rows": rows}
