"""Coverage accounting and scoped counterexamples for the finite experiment domain."""

from checks import require
import json
from fractions import Fraction as F
from repairs import OUT

summary = {}
for name in ["rectangular", "two_point", "mixed_pade"]:
    rows = json.loads((OUT / (name + ".json")).read_text())
    live = [r for r in rows if not r.get("zero_image", False)]
    summary[name] = dict(
        count=len(rows),
        live=len(live),
        positive_surplus=sum((r["surplus"] > 0 for r in live)),
        positive_original_roots=sum((F(r["original_root"]) > 0 for r in live)),
        integer_original_roots=sum((r["original_integer_root"] for r in live)),
        integer_local_roots=sum((r["local_integer_root"] for r in live)),
        max_surplus=max((r["surplus"] for r in live)),
    )
    require(
        all(
            (
                not r["original_integer_root"] and (not r["local_integer_root"])
                for r in live
            )
        ),
        "all((not r['original_integer_root'] and (not r['local_integer_root']) for r in live))",
    )
two = json.loads((OUT / "two_point.json").read_text())
mixed = json.loads((OUT / "mixed_pade.json").read_text())
same = []
for n in [2, 4, 6, 8, 10, 12, 14]:
    a = next(
        (
            r
            for r in two
            if r["L"] == 2 * n and r["n0"] == n and (r["m0"] == r["m1"] == 0)
        )
    )
    b = next((r for r in mixed if r["n"] == r["m"] == r["r"] == r["p"] == n))
    require(
        int(a["A"]) * int(b["B"]) == int(a["B"]) * int(b["A"]),
        "int(a['A']) * int(b['B']) == int(a['B']) * int(b['A'])",
    )
    same.append(n)
summary["balanced_type_I_II_same_direction"] = same
require(2 * F(2, 3) ** 2 > F(1, 2), "2 * F(2, 3) ** 2 > F(1, 2)")
summary["T3_adjacent_transposition_lower_bound_n3"] = "8/9 > 1/2"
lo, hi = (F(1), F(2))
intervals = []
for j in range(1, 7):
    n = 16 * j * j
    lam = F(3**n, 2 ** (n + 2 * j))
    eps = F(1, 3**j)
    mid = (lo + hi) / 2
    x = mid * lam
    m = (2 * x.numerator + x.denominator) // (2 * x.denominator)
    nlo, nhi = ((m - eps) / lam, (m + eps) / lam)
    require(lo <= nlo < nhi <= hi, "lo <= nlo < nhi <= hi")
    lo, hi = (nlo, nhi)
    intervals.append(dict(j=j, n=n, lo=str(lo), hi=str(hi), nearest_integer=str(m)))
summary["sparse_near_integrality_nested_intervals"] = len(intervals)
(OUT / "sparse_intervals.json").write_text(json.dumps(intervals))
(OUT / "summary.json").write_text(json.dumps(summary, indent=2))
print(json.dumps(summary, indent=2))
