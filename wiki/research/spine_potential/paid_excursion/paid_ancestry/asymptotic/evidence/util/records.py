"""Exact finite record bounds and complete native shifted products.

Finite controls only; universal assertions are in the owning proofs.
Every obligation fails explicitly even under python -O.
"""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


import height

PAID = Path(__file__).resolve().parents[4]
CASES = json.loads((PAID / "evidence/assets/inputs.json").read_text())["finite_optima"]


def need(ok, context):
    if not ok:
        raise RuntimeError(context)


def valuation(n, p):
    return height.vp(n, p)


def affine(word, multiplier=3, sign=1):
    P, Q, B = 1, 1, 0
    for bit in word:
        if bit:
            P *= multiplier
            B = multiplier * B + sign * Q
        Q *= 2
    return P, Q, B


def finite_case(case):
    m, H = case["m"], case["H"]
    xs, ls, os, sigma = height.trace(m, H)
    end = min(H, sigma - 1 if sigma is not None else H)
    need(len(set(xs[:end+1])) == end+1, (m, H, "distinct live prefix"))
    B = max(F(xs[u]) / ls[u] for u in range(end+1))
    peak = max(ls[:end+1])
    aligned = [u for u in range(end+1) if u % 4 == 0]
    optimum = max(ls[u] / (u+1) for u in aligned)
    need(str(optimum) == case["optimum"], (m, H, "original optimum"))
    need((2*B*peak)**39 * 4**40 >= (end+1)**40,
         (m, H, "finite census consequence"))
    need(optimum * F(27, 8) * (end+1) >= peak,
         (m, H, "complete four-step rounding cost"))
    tail_end = max(u for u in range(end+1) if xs[u] % 2)
    gamma = F(xs[tail_end]+1) / ls[tail_end]
    shifts = []
    births = []
    signed_charge = F(0)
    last_aligned = 0
    for u in range(tail_end+1):
        y = xs[u]+1
        a, b = valuation(y, 2), valuation(y, 3)
        t = gamma*ls[u] - y
        need(t >= 0, (m, H, u, "finite positive shifted shadow"))
        A, den = 2**u*y, 3**os[u]
        full_product = abs(F(A)-gamma*den)*den / (
            2**(valuation(A, 2)+valuation(den, 2))
            * 3**(valuation(A, 3)+valuation(den, 3)))
        closed = t / (2**a * 3**b)
        need(full_product == closed, (m, H, u, "complete shifted product"))
        if u+a <= tail_end:
            t_end = gamma*ls[u+a] - (xs[u+a]+1)
            need(closed == t_end / 3**(a+b), (m, H, u, "odd run, both valuations"))
            if b and t:
                shifts.append(dict(u=u, x=xs[u], a=a, b=b,
                                   actual=str(closed), omitted_factor=str(3**b)))
        if u+4 <= tail_end:
            word = [x % 2 for x in xs[u:u+4]]
            P, Q, carry = affine(word)
            D = carry + Q - P
            need(Q*(xs[u+4]+1) - P*y == D,
                 (m, H, u, "unchanged-source overlapping identity"))
            if u % 4 == 0:
                signed_charge += F(D, P) / ls[u]
                last_aligned = u+4
                need(signed_charge == F(xs[u+4]+1)/ls[u+4] - (m+1),
                     (m, H, u, "complete signed telescope"))
            b_next = valuation(xs[u+4]+1, 3)
            if D:
                need(min(sum(word)+b, b_next) <= valuation(D, 3),
                     (m, H, u, "three-adic overlap bound"))
                if b_next > b + sum(word):
                    births.append(dict(u=u, x=xs[u], endpoint=xs[u+4],
                                       word="".join(map(str, word)),
                                       b=b, b_next=b_next, odds=sum(word),
                                       original_coefficient=str(ls[u+4]),
                                       relative_coefficient=str(F(P, Q))))
            else:
                need(word == [1]*4 and b_next == b+4,
                     (m, H, u, "unmixed four-step run"))
    if (m, H) == (27, 55):
        witness = next(row for row in births if row["u"] == 40)
        need(xs[40:45] == [1822, 911, 1367, 2051, 3077]
             and witness["b"] == 0 and witness["b_next"] == 4
             and witness["odds"] == 3
             and ls[44] == F(1853020188851841, 17592186044416),
             "the local valuation compression fails at unchanged original27")
    return dict(m=m, H=H, last_live=end, optimum=str(optimum),
                peak=str(peak), rounding_paid=True,
                signed_charge=str(signed_charge), last_aligned_charge=last_aligned,
                missing_three_factor_examples=shifts[:2],
                live_original_local_valuation_births=births[:2])


def four_step_table():
    rows = []
    for word in product((0, 1), repeat=4):
        P, Q, B = affine(word)
        D = B + Q - P
        need(D >= 0 and (D == 0) == all(word), (word, "positive full shifted carry"))
        r = (-B * pow(P, -1, Q)) % Q
        m = r or Q
        xs, _, _, _ = height.trace(m, 4)
        need(tuple(x % 2 for x in xs[:-1]) == word, (word, "positive admission"))
        need(16*(xs[-1]+1)-P*(m+1) == D, (word, "actual endpoint"))
        rows.append(dict(word="".join(map(str, word)), P=P, B=B, D=D,
                         v3_D=valuation(D, 3) if D else None, m=m, end=xs[-1]))
    need(max(row["v3_D"] for row in rows if row["D"]) == 3,
         "the complete mixed four-step valuation bound is three")
    return rows


def fresh_valuation_births():
    # An entire family refutes a bound for the new valuation by the source
    # valuation plus a constant per local record.  All three bits are native.
    rows = []
    for b in (1, 2, 4, 8, 16, 32):
        m = 8 * 3**(b-1) - 3
        xs, ls, _, sigma = height.trace(m, 3)
        need([x % 2 for x in xs[:-1]] == [1, 0, 0], (b, "100 admitted"))
        need(xs[-1] == 3**b-1 and valuation(m+1, 3) == (1 if b == 1 else 0),
             (b, "valuation reset family"))
        need(valuation(xs[-1]+1, 3) == b and ls[-1] == F(3, 8),
             (b, "complete new valuation and contraction"))
        rows.append(dict(b=b, m=str(m), source_v3=valuation(m+1, 3),
                         endpoint=str(xs[-1]), endpoint_v3=b,
                         coefficient=str(ls[-1]), sigma=sigma))
    units = []
    for b in (2, 4, 8, 16, 32):
        m = 32 * 3**(b-1) - 11
        xs, ls, _, sigma = height.trace(m, 5)
        need([x % 2 for x in xs[:-1]] == [1, 0, 0, 0, 0],
             (b, "10000 admission"))
        need(all(x % 3 for x in xs) and valuation(m+1, 3) == 0
             and xs[-1] == 3**b-1 and valuation(xs[-1]+1, 3) == b,
             (b, "unit states do not prevent a fresh valuation"))
        need(ls[-1] == F(3, 32) and sigma == 2,
             (b, "do not discard the local coefficient dip"))
        units.append(dict(b=b, m=str(m), endpoint=str(xs[-1]),
                          word="10000", source_v3=0, endpoint_v3=b,
                          coefficient=str(ls[-1]), sigma=sigma))
    return dict(three_step_rows=rows, unit_five_step_rows=units,
                scope="These local paths dip at time 2; no admission inside a live original is asserted by the families")


def native_controls():
    xs, ls, _, _ = height.trace(5, 12, sign=-1)
    need(xs[::3] == [5]*5 and ls[12] == F(9, 8)**4,
         "positive native minus cycle")
    for u in range(9):
        word = [x % 2 for x in xs[u:u+4]]
        P, Q, B = affine(word, sign=-1)
        D = B - Q + P
        P0, Q0, B0 = affine(word)
        need(D == -(B0+Q0-P0) and Q*(xs[u+4]-1)-P*(xs[u]-1) == D,
             (u, "signed reflection keeps the full local identity"))
    xs5, ls5, _, sigma5 = height.trace(7, 400, multiplier=5)
    bad = [u for u in range(0, 401, 4)
           if (sigma5 is None or u < sigma5) and ls5[u] > (7+1)*(u+1)]
    need(bad, "finite native-five coefficient control")
    u = bad[0]
    return dict(minus=dict(m=5, cycle=[5,7,10,5], rho="9/8",
                           four_step_shift="x-1", carry_sign="opposite; absolute three-adic data agree"),
                five=dict(m=7, H=400, first_aligned_violation=u,
                          x=str(xs5[u]), coefficient=str(ls5[u]),
                          finite_price_ratio=str(ls5[u]/((7+1)*(u+1))),
                          scope="Finite prefix only; no ordinary infinite survivor claimed"))
