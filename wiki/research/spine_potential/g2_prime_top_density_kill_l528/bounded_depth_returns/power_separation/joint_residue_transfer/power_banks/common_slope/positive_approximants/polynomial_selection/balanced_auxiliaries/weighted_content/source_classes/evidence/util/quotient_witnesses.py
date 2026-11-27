"""Recheck stored lift witnesses directly, without lattice reduction."""

from checks import require
import json
from fractions import Fraction as F
from pathlib import Path
from lattice import Case, dot, orbit


def main():
    records = [
        json.loads(line)
        for line in (
            Path(__file__).resolve().parents[1] / "assets" / "quotient_lifts.jsonl"
        )
        .read_text()
        .splitlines()
    ]
    require("len(records) == 9", len(records) == 9)
    for row in records:
        if row["case"] == "T1_actual":
            a, b, M, y0, length = (3, 2, 1, 1, 250)
        else:
            require("row['case'] == 'GE_actual'", row["case"] == "GE_actual")
            a, b, M, y0, length = (
                243,
                128,
                115,
                2608289966896035103518189240573311,
                30,
            )
        ys, e = orbit(y0, a, b, M, length)
        if a == 243:
            require("len(e) == 18", len(e) == 18)
        x, c = (F(b, a), F(M, a - b))
        lower = y0 + F(M, a) * sum((d * x**j for j, d in enumerate(e)))
        upper = lower + c * x ** len(e) if a == 3 else F(y0 + 1)
        C = Case(row["case"], e, ys, a, b, M, upper)
        h, K = (row["h"], row["K"])
        for key in ("beta", "centered_beta"):
            v = row[key]
            require(
                "len(v) == h + 1 and all((isinstance(z, int) for z in v))",
                len(v) == h + 1 and all((isinstance(z, int) for z in v)),
            )
            require(
                "all((dot(v, contact) == 0 for contact in C.contact(h, K)))",
                all((dot(v, contact) == 0 for contact in C.contact(h, K))),
            )
            q = C.q(v, h)
            u = F(dot(v, C.src(h)), b**K)
            require("u.denominator == 1 and u > 0", u.denominator == 1 and u > 0)
            if key == "beta":
                require(
                    "q == row['q'] and u == row['charge']",
                    q == row["q"] and u == row["charge"],
                )
                price = C.price(v, h, K)[0]
                require(
                    "price - 1 == F(row['price_excess'])",
                    price - 1 == F(row["price_excess"]),
                )
                require("price >= u", price >= u)
                if a == 3 and (h, K) == (40, 32):
                    require(
                        "F(1, 2 ** 41) < price - 1 < F(1, 2 ** 40)",
                        F(1, 2**41) < price - 1 < F(1, 2**40),
                    )
                if a == 3 and (h, K) == (120, 70):
                    require(
                        "0 < price - 1 < F(1, 2 ** 102)", 0 < price - 1 < F(1, 2**102)
                    )
            else:
                require(
                    "q == row['centered_q'] and u == row['centered_charge']",
                    q == row["centered_q"] and u == row["centered_charge"],
                )
                price = max(
                    (
                        abs(
                            z * a * q / F(b) ** (h + K + 1)
                            - c * sum(v) / (2 * F(a) ** K)
                        )
                        for z in (lower, upper)
                    )
                ) + c * sum(map(abs, v)) / (2 * F(a) ** K)
                require(
                    "price - 1 == F(row['centered_excess'])",
                    price - 1 == F(row["centered_excess"]),
                )
                require("price >= u", price >= u)
        print(
            f"{row['case']} h={h} K={K}: both stored witnesses pass exact contact, charge and price checks"
        )
    print("All 18 stored witnesses pass")


if __name__ == "__main__":
    main()
