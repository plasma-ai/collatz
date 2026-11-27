"""Exact first tests of seam shadow coupling; finite scope, no order theorem.

Run from the repository root under the memory wrapper. Derived results go to ignored output/.
"""

from fractions import Fraction
from outputs import output_path
import json
import sys

from paid_common import EDGES, step
from cylinders import cover


def check(ok, tag):
    if not ok:
        raise RuntimeError(tag)


def nu(n):
    check(n != 0, "valuation of zero")
    return (abs(n) & -abs(n)).bit_length() - 1


def shadow_v(t, n, bits):
    # X*-1 = 2^(t+6) v*.  No enormous power is materialized.
    mod = 1 << (bits + t + 6)
    g = pow(3, 16 * (n << t), mod)
    delta = (-15 * (g - 1) * pow(17 * g, -1, mod)) % mod
    check(delta % (1 << (t + 6)) == 0, "shadow divisibility")
    return delta >> (t + 6)


def isometries():
    rows = []
    for t in (1, 3, 5, 11, 25):
        for bits in range(1, 12):
            vals = [shadow_v(t, n, bits) for n in range(1, 1 << bits, 2)]
            check(set(vals) == set(range(1, 1 << bits, 2)), ("bijection", t, bits))
            for n in range(1, 1 << bits, 2):
                a = shadow_v(t, n, bits + 1)
                b = shadow_v(t, n + (1 << bits), bits + 1)
                check(
                    (a - b) % (1 << (bits + 1)) == 1 << bits,
                    ("isometry lift", t, bits, n),
                )
            rows.append([t, bits, len(vals)])
    return rows


def neutral_family():
    # A genuine crossing seed with arbitrarily long paired common-22 tails.
    # X=-1/9,Y=1/9 is only the rational center; each finite word has
    # actual positive ordinary lifts constructed explicitly below.
    rows = []
    for d in (3, 9, 15, 27, 63):
        L = ((1 << d) + 1) // 9
        check(9 * L == (1 << d) + 1 and 3 * L + 1 < 1 << d, ("seed", d))
        for n in (1, 2, 8, 20):
            left = [1, 1] + [2] * (2 * n)
            right = [2, 1] + [2] * (2 * n)
            A = sum(left)
            rho = 0
            aa = 0
            for a in left:
                rho = 3 * rho + (1 << aa)
                aa += a
            modulus = 1 << (A + 1)
            X = ((1 << A) - rho) * pow(3 ** len(left), -1, modulus) % modulus
            X += modulus
            Y = (1 << d) * X + L
            x, y = X, Y
            p, q, debt, carry = 0, 3, d, L
            for a, b in zip(left, right):
                check(nu(3 * x + 1) == a and nu(3 * y + 1) == b, ("native lift", d, n))
                check(a in EDGES[p] and b in EDGES[q], ("grammar", d, n))
                p, q = EDGES[p][a], EDGES[q][b]
                x = (3 * x + 1) >> a
                y = (3 * y + 1) >> b
                carry = (3 * carry + 1 - (1 << debt)) >> b
                debt += a - b
                check(y == (1 << debt) * x + carry, "pair identity")
            check(debt == d - 1 and carry == 1 - (1 << debt), "neutral state")
            rows.append(
                {"d": d, "periods": n, "X": X, "Y": Y, "debt": debt, "L": carry}
            )
    return rows


def coupled_covers():
    # Full source height for a fixed reset parameter, all positive odd X.
    # This is an actual coupled first test, not independent prime sampling.
    rows = []
    ms = set(range(1, 33)) | {2**t * n for t in (1, 3, 7, 15, 31) for n in (1, 3, 5, 7)}
    for m in sorted(ms):
        for p in (0, 3):
            z = cover(24 * m + 3, 2, p, max_depth=60, cap=200000, retain=True)
            check(z["complete"], ("incomplete coupled cover", m, p, z["unresolved"]))
            pure = 16 * m + 1
            # Each leaf fixes a native left word and forces a right failure.
            # Counting the positive seed row, use the uniform paired suffix
            # budget and the lower debt after the initial pure segment.
            max_tail = max(c["stop"]["rows"] - pure for c in z["certificate"])
            rows.append(
                {
                    "m": m,
                    "p": p,
                    "nodes": z["nodes"],
                    "max_left_rows": z["max_left_rows"],
                    "max_tail": max_tail,
                    "max_right_rows": max(c["stop"]["rows"] for c in z["certificate"]),
                }
            )
    return rows


def periodic_shadow_checks():
    # Independent modular construction of the L8628 tails. The elementary
    # bound below does not claim to bound the later aperiodic continuation.
    rows = []
    for N in range(1, 25):
        precision = 8 + 5 * N
        goal = 6377 * pow(2025, -1, 1 << precision) % (1 << precision)
        m = 0
        for b in range(6, precision):
            mod = 1 << (b + 1)
            if pow(3, 16 * m, mod) != goal % mod:
                m += 1 << (b - 6)
            check(pow(3, 16 * m, mod) == goal % mod, ("lift", N, b))
        check(m > 0 and m % 8 == 4, ("parameter", N, m))
        check(5 * N <= 26 * m + 2, ("elementary height bound", N, m))
        # Coarse integer-only confinement estimate through the displayed tail.
        total_rows = 16 * m + 6 + 3 * N  # includes positive seed row
        debt_floor = 24 * m - 4 - (3 * N + 1) // 2
        check(debt_floor >= 4 and total_rows <= 4 * debt_floor, ("cone consumer", N, m))
        rows.append(
            {
                "N": N,
                "m": m,
                "precision": precision,
                "total_rows": total_rows,
                "debt_floor": debt_floor,
            }
        )
    return rows


def pure_left_tests():
    # Selected seeds of the pure-left repair, with no height cutoff on X.
    rows = []
    for d in range(3, 25):
        seeds = {1}
        for r in range(1, d):
            for c in range(1, 20, 2):
                L = 1 + (c << r)
                if 3 * L + 1 < 1 << d:
                    seeds.add(L)
        for L in seeds:
            for p in range(4):
                for q in range(4):
                    s = d, L, p, q
                    seen = set()
                    mind = d
                    length = 0
                    while s not in seen:
                        seen.add(s)
                        a = (1, 1, 2, 2)[s[2]]
                        es = [(b, t) for aa, b, t in step(s) if aa == a]
                        if not es:
                            break
                        b, t = es[0]
                        if length == 0 and t[1] >= 0:
                            break
                        check(t[0] > 0, ("pure left zero debt", d, L, p, q, length))
                        mind = min(mind, t[0])
                        s = t
                        length += 1
                        check(length <= 5000, ("pure left guard", d, L, p, q))
                    if length:
                        rows.append([d, L, p, q, length, mind, s in seen and bool(es)])
    return rows


def main():
    output = {}
    for name, fn in [
        ("isometries", isometries),
        ("neutral_family", neutral_family),
        ("periodic_shadows", periodic_shadow_checks),
        ("coupled_covers", coupled_covers),
        ("pure_left", pure_left_tests),
    ]:
        data = fn()
        output[name] = data
        print(name, len(data), flush=True)
        if name == "coupled_covers":
            print("cover worst", max(data, key=lambda z: z["max_tail"]), flush=True)
        if name == "pure_left":
            print("pure left max length", max(data, key=lambda z: z[4]), flush=True)
        output_path("shadow_limits.json").write_text(
            json.dumps(output, indent=2) + "\n"
        )


if __name__ == "__main__":
    main()
