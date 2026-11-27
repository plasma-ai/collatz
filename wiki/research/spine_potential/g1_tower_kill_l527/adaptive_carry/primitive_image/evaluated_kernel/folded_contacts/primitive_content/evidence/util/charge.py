"""Pay each explicit lift and retain rational roots at both coordinates."""

from checks import require
import json
import sys
from math import isqrt, log2
from pathlib import Path
from flint import fmpq as Q, ctx

ctx.threads = 1
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parents[1] / "output"
import candidates as repairs


def roots(c):
    c = list(map(int, c))
    while len(c) > 1 and (not c[-1]):
        c.pop()
    if len(c) == 2:
        return [str(Q(-c[0], c[1]))]
    if len(c) == 3:
        disc = c[1] ** 2 - 4 * c[0] * c[2]
        if disc < 0:
            return []
        t = isqrt(disc)
        if t * t == disc:
            return sorted({str(Q(-c[1] + t, 2 * c[2])), str(Q(-c[1] - t, 2 * c[2]))})
        return [f"({-c[1]} +/- sqrt({disc}))/({2 * c[2]})"]
    return []


def main():
    for name in ("quadratic", "modular", "strong_modular"):
        data = json.loads((HERE / f"{name}.json").read_text())
        for row in data:
            if "missing_through" in row:
                continue
            if name == "quadratic":
                ds, _ = repairs.make_tape(row["family"], 0)
                p = m = row["m"]
                a, _ = repairs.series(ds, 0, m + 1)
                powers = [None, a]
                if row["degree"] == 2:
                    powers.append(
                        [
                            sum((a[i] * a[k - i] for i in range(k + 1)))
                            for k in range(len(a))
                        ]
                    )
                b = list(map(Q, row["polynomial_lift"]))
                W = sum(
                    (
                        abs(b[(j - 1) * (m + 1) + k])
                        * (Q(81, 8) ** j + sum(powers[j][: m - k + 1]))
                        for j in range(1, row["degree"] + 1)
                        for k in range(m + 1)
                    )
                )
                paid = Q(int(row["full_clearing"]), int(row["full_content"])) * W
            else:
                ds = row["depths"]
                p = row["starts"][0] - 1
                m = row["m"]
                a, _ = repairs.series(ds, 0, p + 1)
                heads = [sum(a[: p - i + 1]) for i in range(m + 1)]
                b = list(map(Q, row["polynomial_lift"]))
                U = sum(b)
                V = -sum((c * h for c, h in zip(b, heads)))
                pair, L, g = repairs.primitive([-81 * U + 16 * V, -81 * U])
                require(
                    pair == list(map(int, row["coefficients"])),
                    "pair == list(map(int, row['coefficients']))",
                )
                paid = Q(L, g) * sum(
                    (abs(c) * (162 + 16 * h) for c, h in zip(b, heads))
                )
            height = sum((abs(int(c)) for c in row["coefficients"]))
            require(paid >= height, "paid >= height")
            row["paid_cost"] = str(paid)
            row["paid_gain"] = row["precision"] - log2(int(paid.p)) + log2(int(paid.q))
            row["original_roots"] = roots(row["coefficients"])
            bank = [
                int(c) * (-81) ** j for j, c in enumerate(row["local_coefficients"])
            ]
            row["local_bank_roots"] = roots(bank)
            print(
                name,
                row.get("family", "random"),
                row.get("degree", 1),
                row["m"],
                row.get("N", 1),
                "ordinary",
                round(row["gain"], 3),
                "paid",
                round(row["paid_gain"], 3),
                flush=True,
            )
        (HERE / f"{name}.json").write_text(json.dumps(data))


if __name__ == "__main__":
    main()
