"""Source-core payment tests. No test here proves an infinite source bound."""

from fractions import Fraction as F
from pathlib import Path

from .records import CASES, need
from .carry_envelopes import trace, v2
from .source_carry import RECORD_SOURCES


HERE = Path(__file__).resolve().parent


def coordinates(m):
    y = m + 1
    a = v2(y)
    c = y >> a
    b = 0
    while c % 3 == 0:
        c //= 3
        b += 1
    return a, b, c


def price_cube(m):
    a, b, d = coordinates(m)
    return F(3, 2) ** (3 * a) * (b + 1) ** 2 * (d + 1) ** 3


def lift_exponent(L, base=3, core=5):
    """Least b in [0,2^(L-2)) with core*base^b == -1 mod 2^L."""
    need(L >= 3, "lifting starts at modulus eight")
    b = 1 if base == 3 else 0
    for t in range(3, L):
        mod = 1 << (t + 1)
        if (core * pow(base, b, mod) + 1) % mod:
            b += 1 << (t - 2)
        need((core * pow(base, b, mod) + 1) % mod == 0, (t, "unique exponent lift"))
    return b


def symbolic_family(L):
    # m = 20*3^k-1 is an exact positive integer, but its exponentially many
    # digits are never materialized. A residue modulo 2^H certifies H letters.
    b = lift_exponent(L)
    k = b - 2
    need(k >= 0, "positive symbolic core exponent")
    H = L + 2
    modulus = 1 << H
    r = (20 * pow(3, k, modulus) - 1) % modulus
    rows = trace(r, H)
    need([row["x"] % 2 for row in rows[:H]] == [1, 1, 0] + [1] * (L - 1),
         (L, "complete literal finite word at the original symbolic source"))
    need(all(row["P"] >= row["Q"] for row in rows), (L, "all source prefixes live"))
    aligned = H - H % 4
    P, Q = rows[aligned]["P"], rows[aligned]["Q"]
    actual = F(P, Q * (aligned + 1))
    primitive = F(3, 2) ** 2 * 5
    half_cube_free = actual ** 2 / (F(3, 2) ** 4 * (k + 1) * 6 ** 2)
    two_thirds_cube = actual ** 3 / (F(3, 2) ** 6 * (k + 1) ** 2 * 6 ** 3)
    return dict(L=L, k=k, source=f"20*3^{k}-1", H=H, aligned_u=aligned,
                coefficient_odds=rows[aligned]["o"], ratio=str(actual),
                primitive_price=str(primitive), primitive_fails=actual > primitive,
                half_price_fails=half_cube_free > 1,
                two_thirds_price_fails=two_thirds_cube > 1,
                ratio_to_half_squared=str(half_cube_free),
                ratio_to_two_thirds_cubed=str(two_thirds_cube))


def first_tests():
    sources = set(m for m, H in CASES) | set(RECORD_SOURCES)
    # A fixed, finite native source family with all three source coordinates
    # varied. Complete paths are stopped at the original coefficient dip.
    for a in range(2, 13):
        for b in range(257):
            for d in [1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31]:
                sources.add((1 << a) * 3 ** b * d - 1)
    counters = []
    prepaid_counters = []
    count = states = capped = 0
    largest = F(0)
    witness = None
    for m in sorted(sources):
        count += 1
        price = price_cube(m)
        x, P, Q = m, 1, 1
        for u in range(2001):
            if P < Q:
                break
            states += 1
            now_a, now_b, _now_d = coordinates(x)
            prepaid_ratio = (F(P, Q * (u + 1)) ** 3 * F(3, 2) ** (3 * now_a)
                             * (now_b + 1) ** 2 / price)
            if prepaid_ratio > 1 and len(prepaid_counters) < 8:
                prepaid_counters.append(dict(m=m, coordinates=coordinates(m), u=u, x=x,
                                              current_coordinates=[now_a, now_b, _now_d],
                                              ratio_cubed=str(prepaid_ratio)))
            if u % 4 == 0:
                num, den = P ** 3 * price.denominator, (Q * (u + 1)) ** 3 * price.numerator
                if num * largest.denominator > largest.numerator * den:
                    largest = F(num, den)
                    witness = dict(m=m, coordinates=coordinates(m), u=u, o=None, x=x)
                if num > den and len(counters) < 8:
                    counters.append(dict(m=m, coordinates=coordinates(m), u=u, x=x,
                                         coefficient=str(F(P, Q)), ratio_cubed=str(F(num, den))))
            eps = x % 2
            x = (3 * x + 1) // 2 if eps else x // 2
            P *= 3 if eps else 1
            Q *= 2
        else:
            capped += 1
    return dict(sources=count, live_states=states, horizon_cap=2000, capped=capped,
                counterexamples=counters, prepaid_counterexamples=prepaid_counters,
                maximum_ratio_cubed=str(largest), witness=witness)


def local_potential_failure():
    # W_u=lambda_u*K(x_u)/(u+1). A failure of monotonicity only, not of K(m).
    m = 2 ** 20 - 1
    rows = trace(m, 24)
    values = [F(row["P"], row["Q"] * (row["u"] + 1)) ** 3 * price_cube(row["x"])
              for row in rows]
    need(values[21] > values[20], "the even transition destroys the local core potential")
    need(values[24] > values[20], "four-step alignment does not repair the local potential")
    return dict(m=m, first_u=20, next_u=21, x=rows[20]["x"], next_x=rows[21]["x"],
                source_core=coordinates(m), before=coordinates(rows[20]["x"]),
                after=coordinates(rows[21]["x"]), ratio_cubed=str(values[21] / values[20]),
                aligned_next_u=24, aligned_ratio_cubed=str(values[24] / values[20]))


def literal_decoder_restart():
    m, H = 2 ** 24 - 5, 24
    rows = trace(m, H)
    need("".join(str(r["x"] % 2) for r in rows[:-1]) == "110" * 8,
         "actual repeated 110 control")
    q = 3
    need(all(F(r["P"], r["Q"]) >= F(rows[q]["P"], rows[q]["Q"]) for r in rows[q:]),
         "the whole decoder tail has relative live admission")
    loss = F(rows[q]["P"] * (rows[q]["x"] + 1) * (H - q + 1),
             rows[q]["Q"] * (m + 1) * (H + 1))
    need(loss > 1, "literal decoder induction still loses source price")
    return dict(m=m, H=H, q=q, cut_x=rows[q]["x"], full_relative_admission=True,
                loss=str(loss))


def controls():
    minus = trace(5, 2000, sign=-1)
    price = price_cube(5)
    bad = [r for r in minus if r["u"] % 4 == 0 and
           F(r["P"], r["Q"] * (r["u"] + 1)) ** 3 > price]
    need(bad and all(r["P"] >= r["Q"] for r in minus), "native reflected cycle control")
    five_rows = []
    for L in [14, 32, 64]:
        b = lift_exponent(L, base=5, core=7)
        k = b - 2
        need(k >= 0 and k % 2 == 0, "native-five original source is integral")
        H = L + 2
        modulus = 1 << H
        # m=(28*5^k-1)/3; use 3^{-1} mod 2^H for the exact source cylinder.
        r = ((28 * pow(5, k, modulus) - 1) * pow(3, -1, modulus)) % modulus
        rows = trace(r, H, multiplier=5)
        need([row["x"] % 2 for row in rows[:-1]] == [1, 1, 0] + [1] * (L - 1),
             "native-five literal source word")
        need(all(row["P"] >= row["Q"] for row in rows), "native-five complete live admission")
        u = H - H % 4
        score = F(rows[u]["P"], rows[u]["Q"] * (u + 1))
        budget_cubed = F(5, 2) ** 6 * (k + 1) ** 2 * 8 ** 3
        five_rows.append(dict(L=L, k=k, source=f"(28*5^{k}-1)/3", u=u,
                              two_thirds_fails=score ** 3 > budget_cubed,
                              comparison_cubed=str(score ** 3 / budget_cubed)))
    need(any(r["two_thirds_fails"] for r in five_rows), "native-five exponent contrast")
    return dict(minus_three=dict(m=5, first_aligned_failure=bad[0]["u"],
                                coefficient=str(F(bad[0]["P"], bad[0]["Q"]))),
                native_five=five_rows)
