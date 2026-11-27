"""Exact finite checks for L1455 and L1456.

Fractions and integer gcds decide all checks. Diagnostic logarithms never
decide a check or warrant an asymptotic claim. This is author evidence.
"""

from __future__ import annotations

import sys
import math
import random
from fractions import Fraction as F
from itertools import combinations

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)
CHECKS = 0
CONTEXT = 'initialization'


def check(condition):
    global CHECKS
    CHECKS += 1
    caller = sys._getframe(1).f_code.co_name
    CHECKER.check(f'{CONTEXT}/{caller}/{CHECKS}', bool(condition))


def log2(n):
    if isinstance(n, F):
        return log2(n.numerator) - log2(n.denominator)
    check(n > 0)
    bits = n.bit_length()
    return math.log2(n) if bits < 1000 else bits - 60 + math.log2(n >> (bits - 60))


def egcd(a, b):
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    check(old_s * a + old_t * b == old_r)
    return old_r, old_s, old_t


def lattice_basis(rows):
    """Integer row lattice, rank one or two, via projection and vertical gcd."""
    gx = gy = 0
    for u, v in rows:
        ng, a, b = egcd(gx, u)
        gy, gx = a * gy + b * v, ng
    check(gx > 0)
    vertical = 0
    for u, v in rows:
        check(u % gx == 0)
        vertical = math.gcd(vertical, v - (u // gx) * gy)
    if not vertical:
        return [(gx, gy)]
    gy %= vertical
    basis = [(gx, gy), (0, vertical)]
    for u, v in rows:
        check((v - (u // gx) * gy) % vertical == 0)
    if len(rows) <= 16:
        det_gcd = 0
        for (u, v), (uu, vv) in combinations(rows, 2):
            det_gcd = math.gcd(det_gcd, u * vv - uu * v)
        check(det_gcd == gx * vertical)
    return basis


def gauss(basis):
    """An exact two-dimensional reduction, not a claim of l1 optimality."""
    u, v = basis
    dot = lambda a, b: a[0] * b[0] + a[1] * b[1]
    while True:
        if dot(v, v) < dot(u, u):
            u, v = v, u
        n, den = dot(u, v), dot(u, u)
        k = (2 * n + den) // (2 * den)
        if k == 0:
            break
        v = (v[0] - k * u[0], v[1] - k * u[1])
    check(abs(u[0] * v[1] - u[1] * v[0]) == basis[0][0] * basis[1][1])
    return u, v


def reset_data(ds, gs, q=3, c=1):
    s, t, e = [0], [0], [0]
    for j, g in enumerate(gs):
        e.append(q ** ds[j] * e[-1] + c * (2**g - 1) * 2 ** t[-1])
        s.append(s[-1] + ds[j])
        t.append(t[-1] + g + ds[j + 1])
    return s, t, e


def image_rows(ds, gs, n, q=3, c=1, constant_gap=False, actual_bank=None):
    """First n+1 reset rows; bank m0 is the common affine variable."""
    s, t, e = reset_data(ds, gs, q, c)
    if constant_gap:
        check(len(set(gs)) == 1 and min(ds[:n + 1]) == ds[0])
        dstar, precision = ds[0], gs[0] + min(ds[1:n + 2])
        a0 = 1
        tolls = [1] * (n + 1)
    else:
        dstar, precision = 1, 2
        a0 = 2 ** gs[0] - 1
        tolls = [2**g - 1 for g in gs]
    den = 2 ** t[n]
    rows = []
    for j in range(1, n + 1):
        slope = a0 * q ** (s[j] + ds[j] - dstar) - tolls[j] * q ** (ds[0] - dstar) * 2 ** t[j]
        intercept = a0 * q ** (ds[j] - dstar) * e[j]
        check(slope % 2 == 1)
        rows.append((slope * 2 ** (t[n] - t[j]), intercept * 2 ** (t[n] - t[j])))
    modulus = 2 ** (t[n] + precision)
    r = (-e[n + 1] * pow(q ** s[n + 1], -1, modulus)) % modulus
    check(r % 2 == 1)
    for u, v in rows:
        check((u * r + v) % modulus == 0)
    basis = lattice_basis(rows)
    record = {"rank": len(basis), "n": n, "t": t[n], "precision": precision}
    if len(basis) == 2:
        gu, vertical = basis[0][0], basis[1][1]
        check(gu % 2 == 1 and vertical % modulus == 0)
        bv = vertical // modulus
        record.update(index=gu * bv, projection_gcd=gu, vertical_factor=bv)
        reduced = gauss(basis)
        height = max(abs(u) + abs(v) for u, v in reduced)
        bound = F(2**precision * den, height)
        if actual_bank is not None:
            check(bound <= actual_bank)
            check(actual_bank % modulus == r)
        record["pair_bound_log2"] = round(log2(bound), 6)
        record["same_sign_reduced"] = sum(u * v >= 0 for u, v in reduced)
    return record, basis


def exact_ramp_tests():
    summaries = []
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for d in (1, 4, 11):
            for h in (1, 2, 3):
                for g in (1, 2, 4):
                    ds = [d + h * i for i in range(26)]
                    gs = [g] * 25
                    expected = (2**g - 1) * q**h * (q**h - 2**h)
                    for n in (2, 3, 4, 8, 16, 24):
                        record, _ = image_rows(ds, gs, n, q, c, True)
                        check(record["index"] == expected)
                    if d == 4 and h == 1 and g == 1:
                        summaries.append({"q": q, "c": c, **record})
    return summaries


def general_image_tests():
    rng = random.Random(1452)
    families = []
    families.append(("ramp", [4 + j for j in range(82)], [1] * 81))
    d = 4
    ds = []
    for j in range(82):
        ds.append(d)
        d += (j.bit_count() % 2)
    families.append(("bounded_increment", ds, [1] * 81))
    ds = []
    for d in range(10, 35):
        ds.extend([d] + [1] * (d // 4))
    families.append(("shallow_bursts", ds, [1] * (len(ds) - 1)))
    for j in range(24):
        families.append((f"arbitrary_{j}", [rng.randrange(1, 18) for _ in range(42)], [rng.randrange(1, 8) for _ in range(41)]))
    output = []
    for label, ds, gs in families:
        previous = None
        records = []
        for n in range(2, len(gs)):
            record, _ = image_rows(ds, gs, n)
            if record["rank"] == 2:
                if previous is not None:
                    check(previous["index"] % record["index"] == 0)
                    check(previous["projection_gcd"] % record["projection_gcd"] == 0)
                    check(previous["vertical_factor"] % record["vertical_factor"] == 0)
                previous = record
            if n in (2, 3, 4, 8, 16, 32, 64, len(gs) - 1):
                records.append(record)
        output.append({"family": label, "records": records})
    return output


def cycle_controls():
    result = []
    for q, c, d, g in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3)):
        check(q**d + c * (2**g - 1) == 2 ** (d + g))
        record, basis = image_rows([d] * 14, [g] * 13, 12, q, c)
        check(record["rank"] == 1)
        check(basis[0][0] + basis[0][1] == 0)
        result.append({"q": q, "c": c, "depth": d, "gap": g, "rank": 1, "root": 1})
    # A fixed-index sublattice does not transfer a cone certificate with the
    # old modulus uniformly: 3 L_s is bounded by the rational point 1/3.
    for s in range(2, 11):
        modulus = 2**s
        r = pow(3, -1, modulus)
        for u in range(1, 2 * modulus):
            v = (-u * r) % modulus
            uu, vv = 3 * u, 3 * v
            check((uu * F(1, 3) + vv).denominator == 1)
            check((uu * F(1, 3) + vv).numerator % modulus == 0)
            check(F(modulus - vv, uu) <= F(1, 3))
    return result


def actual_full_rank_controls():
    output = []
    for q, c, seed in ((3, 1, 7), (3, -1, 17), (5, 1, 17)):
        ds, gs, x = [], [], seed
        y = (q - 2) * seed + c
        depth = (y & -y).bit_length() - 1
        bank = y // 2**depth
        for _ in range(68):
            check(x > 0 and x % 2 == 1)
            d = 0
            while x % 2:
                x = (q * x + c) // 2
                d += 1
                check(d < 100)
            g = 0
            while x % 2 == 0:
                x //= 2
                g += 1
            ds.append(d)
            gs.append(g)
        previous = None
        records = []
        for n in (4, 8, 16, 32, 64):
            record, basis = image_rows(ds, gs[:-1], n, q, c, actual_bank=bank)
            check(record["rank"] == 2)
            if (q, c, seed, n) == (3, 1, 7, 4):
                check(record["t"] == 11)
                check(basis == [(9, 8183), (0, 8192)])
                check(record["index"] == 9)
            if previous is not None:
                check(previous % record["index"] == 0)
            previous = record["index"]
            records.append(record)
        output.append({"q": q, "c": c, "seed": seed, "bank": bank, "records": records})
    return output


def coefficient_tests():
    output = []
    alpha = math.log2(3)
    for i in (4, 8, 16, 32, 64, 128):
        k, d0 = i, 4
        ds = [d0 + j for j in range(2 * i + 3)]
        s, t, e = reset_data(ds, [1] * (len(ds) - 1))
        beta = 0
        coords = []
        for j in range(k):
            exponent = sum(ds[i + j + 1:i + k])
            coords.append(3**exponent * 2**beta)
            beta += ds[i + j + 1] + 1
        merged = sum(coords)
        check(math.gcd(merged, 6) == 1)
        check(math.gcd(coords[0], coords[-1]) == 1)
        max_norms = []
        for j in range(k - 1):
            a, b = 2 ** (ds[i + j + 1] + 1), 3 ** ds[i + j + 1]
            check(a * coords[j] == b * coords[j + 1])
            check(math.gcd(a, b) == 1)
            max_norms.append(max(a, b))
        check(math.prod(max_norms) == coords[0])
        rho = 2 * F(2, 3) ** ds[i + 1]
        check(merged * (1 - rho) <= coords[0])
        bank_lower = F(3 ** s[i], 2 ** t[i])
        H_lower = (1 - rho) * 3 ** ds[i] * bank_lower
        Fdepth = sum(ds[i + 1:i + k + 1])
        output.append({
            "start": i, "blocks": k, "future_depth_sum": Fdepth,
            "bank_relation_logheight_lower_over_depth": round(log2(H_lower) / Fdepth, 8),
            "carry_basis_sum_logheight_over_depth": round(sum(log2(x) for x in max_norms) / Fdepth, 8),
            "hadamard_logheight_lower_over_depth": round((log2(coords[0]) - (k - 1) * math.log2(k) / 2) / Fdepth, 8),
            "merged_outside_S_logcost_over_depth": round(log2(merged) / Fdepth, 8),
            "limiting_bank_lower_ratio": (alpha - 1) / 3,
        })
    return output


def main() -> int:
    """Run every declared exact family without relying on cached output."""
    global CONTEXT
    evidence_parser(__doc__, quick=False).parse_args()
    for routine in (
        exact_ramp_tests,
        general_image_tests,
        cycle_controls,
        actual_full_rank_controls,
        coefficient_tests,
    ):
        CONTEXT = routine.__name__
        routine()
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
