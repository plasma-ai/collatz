"""Whole-future analytic-floor control with a literal finite paid bank.

The input uses L8787's formal odd clocks and starts at 63; it ceases to be
literal at clock 7. Every smaller candidate is an ordinary integer. The
written argument, not this finite computation, supplies the infinite bounds.
"""

from fractions import Fraction
import json
from pathlib import Path


def output_path(name):
    path = Path(__file__).resolve().parents[1] / "output"
    path.mkdir(exist_ok=True)
    return path / name


from bank_models import check, cycle_entry, guards, odds, run_lengths, step


def log2_floor_ratio(num, den):
    ans = num.bit_length() - den.bit_length()
    if (num < (den << ans)) if ans >= 0 else ((num << -ans) < den):
        ans -= 1
    return ans


n, K = 63, 200
p = [log2_floor_ratio(25 * 3 ** k, (k + 5) ** 2) for k in range(K + 12)]
check(p[0] == 0 and all(b - a in (1, 2) for a, b in zip(p, p[1:])), "formal clocks")
runs = run_lengths(p)
check(max(runs[:-10]) <= 8, "finite bounded-run check")
formal_odd = set(p)
x = n
first_mismatch = None
for t in range(p[-1]):
    if (x % 2 == 1) != (t in formal_odd):
        first_mismatch = dict(time=t, state=x, required_bit=int(t in formal_odd))
        break
    x = step(x)
check(first_mismatch == dict(time=7, state=364, required_bit=1), "literal failure")
Nn = n
for k in range(K):
    Nn = 3 * Nn + 2 ** p[k]
Hn = Fraction(Nn, 3 ** K)
check(n < Hn < n + 2, "finite input height bound")
rows = []
for m in range(1, n):
    q, ys = odds(m, K + 12)
    t1, k1 = cycle_entry(m)
    Qp = Qm = 0
    for k in range(K):
        diff = 2 ** q[k] - 2 ** p[k]
        Qp = 3 * Qp + max(0, diff)
        Qm = 3 * Qm + max(0, -diff)
    Qp, Qm = Fraction(Qp, 3 ** K), Fraction(Qm, 3 ** K)
    Hm = Fraction(2 ** q[K] * ys[K], 3 ** K)
    check(Hm - Hn == m - n + Qp - Qm, "complete charge identity")
    check(Qm < 2, "finite total refund upper bound")
    C, V, erased = guards(p, q, runs, k1 + 1)
    C2, V2, erased2 = guards(p, q, runs, K)
    check((C, V, erased) == (C2, V2, erased2), "guard stabilization on cycle")
    rows.append(dict(m=m, t1=t1, k1=k1, coefficient=str(Fraction(2) ** (t1 - 2 * k1)),
                     Q200_plus=str(Qp), Q200_minus=str(Qm), whole_C=C, whole_V=V,
                     whole_Qplus="infinity"))
result = dict(n=n, input_first_literal_failure=first_mismatch,
              input_H200=str(Hn), input_Hinfinity_upper="65 (strict)",
              K1=max(row["k1"] for row in rows),
              least_cycle_coefficient=str(min(Fraction(row["coefficient"]) for row in rows)),
              maximum_C=max(row["whole_C"] for row in rows),
              maximum_V=max(row["whole_V"] for row in rows),
              members=rows)
output_path("formal_floor.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: v for k, v in result.items() if k not in ("members", "input_H200")}, indent=2))
print("All 62 members: complete charge diverges; finite complete guards; all exact checks pass.")
