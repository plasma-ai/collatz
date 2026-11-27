"""Source-value majorants from nonnegative mixtures of rotation clocks.

Mixed forcing need not itself be a power of two. Only the desired forcing
is decoded, after full-determinant admission. Rational LP witnesses are
checked directly; this is a test of the bound, not an existence supplier.
"""

import json
from fractions import Fraction as F
from output_paths import OUTPUT_DIR

from sympy import Rational as Q
from sympy.solvers.simplex import linprog

from rounding_graphs import cycle, need
from rotation_exchange import profiles, word
from rotation_envelope import membership


def test(name, e, v, m, b):
    k = len(e)
    pp = profiles(e)
    hh = membership(e, v)["height"]
    xs = cycle(e, m, b)
    target = cycle(word(e, hh), m, b)
    aa = [[F(2) ** pp[j][i] for j in range(k)] for i in range(k)]
    qq = [F(2) ** h for h in hh]
    matrix = [[-Q(x) for x in row] for row in aa]
    rhs = [-Q(x) for x in qq]
    records = []
    for i in range(k):
        cc = [Q(aa[i][j] * xs[(i + j) % k] / qq[i]) for j in range(k)]
        opt, coeffs = linprog(cc, matrix, rhs)
        coeffs = list(map(F, coeffs))
        fields = [sum(x * c for x, c in zip(row, coeffs)) for row in aa]
        need(
            all(c >= 0 for c in coeffs) and all(t >= q for t, q in zip(fields, qq)),
            "positive cover exact rational inequalities",
        )
        value = sum(c * F(a) for c, a in zip(coeffs, cc))
        need(value == F(opt) and value >= target[i], "cover value verified")
        dualopt, dual = linprog(
            [-Q(t) for t in qq],
            [[Q(aa[ell][j]) for ell in range(k)] for j in range(k)],
            cc,
        )
        dual = list(map(F, dual))
        need(all(z >= 0 for z in dual), "nonnegative dual weights")
        need(
            all(
                sum(aa[ell][j] * dual[ell] for ell in range(k)) <= F(cc[j])
                for j in range(k)
            ),
            "dual cover inequalities",
        )
        need(
            sum(q * z for q, z in zip(qq, dual)) == value == -F(dualopt),
            "exact primal-dual certificate; no numerical optimizer premise",
        )
        strict = any(t > q for t, q in zip(fields, qq))
        if strict:
            need(value > target[i], "strict positive inverse")
        certified = value < max(xs) or value == max(xs) and strict
        record = {
            "phase": i,
            "value": str(value),
            "target_value": str(target[i]),
            "coefficients": list(map(str, coeffs)),
            "strict": strict,
            "dual": list(map(str, dual)),
            "certified": certified,
        }
        records.append(record)
        print(name, i, "bound", value, "M", max(xs), "certified", certified, flush=True)
    return {
        "name": name,
        "source": e,
        "target": v,
        "m": m,
        "b": b,
        "height": hh,
        "rank_certified": all(r["certified"] for r in records),
        "records": records,
    }


def main():
    hard = (1, 1, 1, 1, 3, 1, 1, 1, 1, 2, 2, 4, 1, 2, 1, 2, 2)
    low = (1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5)
    retained = (1,) * 12 + (2, 3, 7)
    # The first retained target leaves the pure lower-envelope class;
    # the second is a control inside it.
    data = json.loads((OUTPUT_DIR / "rotation_envelope.json").read_text())
    rr = next(r for r in data if r["name"] == "retained")
    outside = next(
        tuple(t["first"]["word"])
        for t in rr["targets"]
        if not t["represented_rotations"]
    )
    tests = [
        ("hard5", hard, low, 3, 5),
        ("retained_outside", retained, outside, 3, 1),
        ("five13", (1, 1, 5), (1, 3, 3), 5, 1),
    ]
    out = [test(*t) for t in tests]
    (OUTPUT_DIR / "positive_majorants.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
