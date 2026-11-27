"""Recheck recorded witnesses and summarize only exact certified quantities."""

from checks import require
import json
import math
from pathlib import Path
from two_free import Q, away6, fmpz_mat, matmul, r

HERE = Path(__file__).resolve().parents[1] / "output"


def integer_gain(precision, cost):
    cost = Q(cost)
    k = int(cost.p).bit_length() - int(cost.q).bit_length()
    if cost > Q(2) ** k:
        k += 1
    require(
        cost <= Q(2) ** k and cost > Q(2) ** (k - 1),
        "cost <= Q(2) ** k and cost > Q(2) ** (k - 1)",
    )
    return precision - k


def check(record, family):
    ds, starts, m = (record["depths"], record["starts"], record["m"])
    a, S = r.series(ds, 0, len(ds) - 1)
    C = [
        [sum((a[k - i] for k in range(s, t))) for i in range(m + 1)]
        for s, t in zip(starts, starts[1:])
    ]
    p = starts[0] - 1
    E = [[Q(1)] * (m + 1), [-sum(a[: p - i + 1]) for i in range(m + 1)]]
    K = [[int(x) for x in row] for row in record["saturated_kernel"]]
    require(
        math.gcd(
            *(
                int(fmpz_mat([K[i], K[j]]).det())
                for i in range(m + 1)
                for j in range(i + 1, m + 1)
            )
        )
        == 1,
        "math.gcd(*(int(fmpz_mat([K[i], K[j]]).det()) for i in range(m + 1) for j in range(i + 1, m + 1))) == 1",
    )
    require(
        all((not x for row in matmul(C, K) for x in row)),
        "all((not x for row in matmul(C, K) for x in row))",
    )
    w = [S[k] + k for k in range(len(S))]
    H = 4 + sum((w[s - j - 1] for j, s in enumerate(starts)))
    H -= sum((w[s - j - 2] for j, s in enumerate(starts[:-1])))
    require(H == record["H"], "H == record['H']")
    bound = max((d["precision"] for d in record["directions"])) + 100
    longer = ds + [ds[-1] + i + 1 for i in range(1000)]
    source = r.fast_source(longer, bound)
    ceiling = S[-1] + len(S) - 1 - 4
    root_counts = [0, 0]
    for d in record["directions"]:
        b = list(map(int, d["polynomial_lift"]))
        require(math.gcd(*b) == 1, "math.gcd(*b) == 1")
        require(
            all((not sum((x * y for x, y in zip(row, b))) for row in C)),
            "all((not sum((x * y for x, y in zip(row, b))) for row in C))",
        )
        U, V = [sum((x * y for x, y in zip(row, b))) for row in E]
        raw, clear, gcd = r.primitive([-81 * U, -81 * U + 16 * V])
        require(
            raw == list(reversed(list(map(int, d["coefficients"])))),
            "raw == list(reversed(list(map(int, d['coefficients']))))",
        )
        value = (raw[0] * source + raw[1]) % (1 << bound)
        require(
            value and r.v2(value) == d["precision"] < ceiling,
            "value and r.v2(value) == d['precision'] < ceiling",
        )
        paid = Q(clear, gcd) * sum(
            (abs(z) * Q(w) for z, w in zip(b, record["weights"]))
        )
        require(
            paid == Q(d["paid"]) and paid >= sum((abs(z) for z in raw)),
            "paid == Q(d['paid']) and paid >= sum((abs(z) for z in raw))",
        )
        d["paid_clearing"], d["paid_content"] = (str(clear), str(gcd))
        require(
            away6(gcd) == int(d["content_away6"]),
            "away6(gcd) == int(d['content_away6'])",
        )
        require(
            int(record["smith2_away6"]) % away6(gcd) == 0,
            "int(record['smith2_away6']) % away6(gcd) == 0",
        )
        root = -Q(raw[1], raw[0]) if raw[0] else None
        if root is not None and root > 0:
            root_counts[0] += 1
            root_counts[1] += root.q == 1
        require(
            str(root) == d["original_root"]
            if root is not None
            else d["original_root"] is None,
            "str(root) == d['original_root'] if root is not None else d['original_root'] is None",
        )
        d["bank_root"] = str((root + 1) / 16) if root is not None else None
        d["certified_paid_gain"] = integer_gain(d["precision"], paid)
    by_gain = sorted(
        record["directions"], key=lambda d: d["certified_paid_gain"], reverse=True
    )
    first = by_gain[0]
    a0, b0 = map(int, first["coefficients"])
    second = next(
        (
            d
            for d in by_gain
            if a0 * int(d["coefficients"][1]) - b0 * int(d["coefficients"][0])
        )
    )
    maximal = [d for d in by_gain if d["content_away6"] == record["smith2_away6"]]
    result = dict(
        family=family,
        m=m,
        N=record["N"],
        H=H,
        starts=starts,
        checked_directions=len(record["directions"]),
        best_paid=first["paid_gain"],
        best_certified=first["certified_paid_gain"],
        independent_certified=second["certified_paid_gain"],
        best_maximal_paid=max((d["paid_gain"] for d in maximal)),
        positive_rational_roots=root_counts[0],
        positive_integer_roots=root_counts[1],
        maximal_content_bits=math.log2(int(record["smith2_away6"])),
        modulus=3 ** record["N"] - 2 ** record["N"],
        retained_modulus=math.gcd(
            3 ** record["N"] - 2 ** record["N"], int(record["smith2_away6"])
        ),
        first=first["label"],
        second=second["label"],
    )
    print(
        family,
        m,
        record["N"],
        "H",
        H,
        "directions",
        result["checked_directions"],
        "gains",
        result["best_certified"],
        result["independent_certified"],
        "maximal paid",
        round(result["best_maximal_paid"], 3),
        "roots",
        root_counts,
        flush=True,
    )
    return result


def main():
    result = []
    for family in ("two_free", "nonrecurrent"):
        path = HERE / f"{family}.json"
        records = json.loads(path.read_text())
        for record in records:
            result.append(check(record, family))
        path.write_text(json.dumps(records))
    (HERE / "summary.json").write_text(json.dumps(result))


if __name__ == "__main__":
    main()
