"""Quantitative Boolean-rank content and low-rank perturbation first tests."""

from util.checks import require
import itertools
import json
import math
from fractions import Fraction as F
from math import comb, gcd
from flint import fmpz_mat
from util.common import TMP, H, orbit, code_lcg
from util.exterior import content


def rank2(rows):
    pivots = {}
    for row in rows:
        z = sum((int(b % 2) << j for j, b in enumerate(row)))
        while z:
            j = z.bit_length() - 1
            if j in pivots:
                z ^= pivots[j]
            else:
                pivots[j] = z
                break
    return len(pivots)


def weight(m, k):
    """Sum of the k smallest nonempty Boolean-monomial 2-adic weights."""
    if k > 2**m - 1:
        return None
    total = 0
    for j in range(1, m + 1):
        n = min(k, comb(m, j))
        total += (j - 1) * n
        k -= n
        if not k:
            return total
    require("boolean_content:38: not k", not k)
    return total


def v2(n):
    require("boolean_content:43: n", n)
    return (abs(n) & -abs(n)).bit_length() - 1


def minor_bound_bits(h, w):
    return (h + 1) * math.log2(h + 1) / 2 - h - w


def exhaustive():
    count = 0
    nontrivial = 0
    for h, N in ((2, 3), (3, 4)):
        for flat in itertools.product((0, 1), repeat=h * N):
            rows = [list(flat[i * N : (i + 1) * N]) for i in range(h)]
            if fmpz_mat(rows).rank() < h:
                continue
            m = rank2(rows)
            w = weight(m, h)
            require("boolean_content:61: w is not None", w is not None)
            g = content(rows)
            require("boolean_content:63: g % 2 ** w == 0", g % 2**w == 0)
            nontrivial += w > 0
            count += 1
    return dict(full_rank_matrices=count, nontrivial_bounds=nontrivial)


def held_rows():
    tm = [j.bit_count() % 2 for j in range(270)]
    lcg = list(code_lcg(1, 270))
    yt, t1 = orbit(1, 3, 2, 1, 270)
    yg, ge = orbit(2608289966896035103518189240573311, 243, 128, 115, 30)
    ans = []
    for name, e, limits in [
        ("TM", tm, (32, 64, 128)),
        ("LCG", lcg, (32, 64, 128)),
        ("T1_actual", t1, (32, 64, 128)),
        ("GE_actual", ge, (7,)),
    ]:
        for lim in limits:
            h = max((k for k in range(1, lim + 1) if H(e, k + 1, 0) % 3))
            D = [[e[h + 1 + j - i] for i in range(h + 1)] for j in range(h)]
            m = rank2(D)
            w = weight(m, h)
            g = content(D)
            require("boolean_content:83: g % 2 ** w == 0", g % 2**w == 0)
            ans.append(
                dict(
                    name=name,
                    h=h,
                    rank_mod2=m,
                    forced_2adic_content=w,
                    actual_2adic_content=v2(g),
                    coefficient_bound_bits=minor_bound_bits(h, w),
                )
            )
    return ans


def perturbations():
    traces = json.loads((TMP / "trace_content.json").read_text())
    out = []
    for rec in traces:
        m, h, word = (rec["m"], rec["h"], rec["word"])
        e0 = (word * 3)[: 2 * h + 2]
        D0 = [[e0[h + 1 + j - i] for i in range(h + 1)] for j in range(h)]
        require("boolean_content:97: rank2(D0) == m", rank2(D0) == m)
        for t in (0, 1, 2, 4, 8):
            if t >= h:
                continue
            e = e0[:]
            for j in range(t):
                e[2 * h - j] ^= 1
            D = [[e[h + 1 + j - i] for i in range(h + 1)] for j in range(h)]
            delta = fmpz_mat(D) - fmpz_mat(D0)
            erank = delta.rank()
            require("boolean_content:107: erank <= t", erank <= t)
            if fmpz_mat(D).rank() < h:
                out.append(dict(m=m, h=h, t=t, rank_lost=True))
                continue
            w = weight(m, h - erank)
            g = content(D)
            require("boolean_content:113: g % 2 ** w == 0", g % 2**w == 0)
            null, dim = fmpz_mat(D).nullspace()
            require("boolean_content:115: dim == 1", dim == 1)
            beta = [int(null[i, 0]) for i in range(h + 1)]
            gg = gcd(*beta)
            beta = [z // gg for z in beta]
            maxbeta = max(map(abs, beta))
            require(
                "boolean_content:121: maxbeta ** 2 * 2 ** (2 * h + 2 * w) <= (h + 1) ** (h + 1)",
                maxbeta**2 * 2 ** (2 * h + 2 * w) <= (h + 1) ** (h + 1),
            )
            out.append(
                dict(
                    m=m,
                    h=h,
                    t=t,
                    rank_lost=False,
                    perturbation_rank=erank,
                    rank_mod2=rank2(D),
                    forced_2adic_content=w,
                    full_content=g,
                    actual_2adic_content=v2(g),
                    prime_selected=bool(H(e, h + 1, 0) % 3),
                    max_coefficient_bits=math.log2(maxbeta),
                    coefficient_bound_bits=minor_bound_bits(h, w),
                    primitive_norm=sum(map(abs, beta)),
                )
            )
    return out


def rates():
    ans = []
    for a, b, M, name in (
        (243, 128, 115, "GE"),
        (9, 8, 1, "literal_9_8"),
        (2187, 2048, 1, "literal_2187_2048"),
        (3, 2, 1, "T1"),
        (5, 2, 1, "native_5"),
        (3125, 128, 1, "native_five_power_rate_only"),
    ):
        ans.append(
            dict(name=name, coefficient_rate_ceiling=2 * math.log2(b) - math.log2(a))
        )
    return ans


def local_contraction_counterexample():
    m, P = (14, 2**14 - 1)

    def mul(x, y, poly):
        z = 0
        while y:
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x & 1 << m:
                x ^= poly
        return z

    def power(x, n, poly):
        z = 1
        while n:
            if n & 1:
                z = mul(z, x, poly)
            x = mul(x, x, poly)
            n >>= 1
        return z

    poly = next(
        (
            1 << m | low
            for low in range(1, 1 << m, 2)
            if power(2, P, 1 << m | low) == 1
            and all((power(2, P // p, 1 << m | low) != 1 for p in (3, 43, 127)))
        )
    )
    seen = set()
    word = []
    u = 1
    for _ in range(P):
        seen.add(u)
        z, t = (0, u)
        for _ in range(m):
            z ^= t
            t = mul(t, t, poly)
        require("boolean_content:172: z in (0, 1)", z in (0, 1))
        word.append(z)
        u = mul(u, 2, poly)
    require(
        "boolean_content:175: u == 1 and len(seen) == P and (sum(word) == 2 ** (m - 1))",
        u == 1 and len(seen) == P and (sum(word) == 2 ** (m - 1)),
    )
    a, b = (243, 128)
    x = F(b, a)
    sigma2_lower = F(sum(word)) - (1 + x) / (1 - x)
    contraction_threshold_squared = F(b * b, a) ** 2
    require(
        "boolean_content:180: sigma2_lower > contraction_threshold_squared",
        sigma2_lower > contraction_threshold_squared,
    )
    return dict(
        m=m,
        field_polynomial=poly,
        period=P,
        first_row_content=1,
        first_row_ones=sum(word),
        weighted_projection_squared_lower=sigma2_lower.as_integer_ratio(),
        local_target_squared=contraction_threshold_squared.as_integer_ratio(),
        terminal_content_exponent=(m - 2) * (P - 1) // 2,
        terminal_primitive_norm_squared=P,
    )


def main():
    out = {}
    for fn in (
        exhaustive,
        held_rows,
        perturbations,
        rates,
        local_contraction_counterexample,
    ):
        out[fn.__name__] = fn()
        (TMP / "press_boolean_content.json").write_text(json.dumps(out, indent=2))
        print(fn.__name__, json.dumps(out[fn.__name__]), flush=True)


if __name__ == "__main__":
    main()
