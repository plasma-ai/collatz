"""Replay all retained positive-cone certificates without numerical optimization."""

from checks import require
import json
from pathlib import Path
from fractions import Fraction as F
from math import gcd, comb
from lattice import Case, orbit, dot, trace_word
from fixtures import source_for_word


def cases():
    out = {}
    ys, e = orbit(1, 3, 2, 1, 250)
    xi = (
        1
        + F(1, 3) * sum((v * F(2, 3) ** j for j, v in enumerate(e)))
        + F(2, 3) ** len(e)
    )
    out["T1_actual"] = Case("T1_actual", e, ys, 3, 2, 1, xi)
    for name, y0, n in (
        ("GE_actual", 2608289966896035103518189240573311, 18),
        ("width_2_counter", 346555993050322616401207176290369536, 16),
    ):
        ys, e = orbit(y0, 243, 128, 115, n)
        require("len(e) == n", len(e) == n)
        out[name] = Case(name, e, ys, 243, 128, 115, F(y0 + 1))
    ys, e = orbit(1, 5, 2, 1, 80)
    out["five_complete"] = Case("five_complete", e, ys, 5, 2, 1, F(4, 3))
    base = trace_word()
    target = [0, 1, 1] * 2 + [1]
    phase = next(
        (i for i in range(127) if [base[(i + j) % 127] for j in range(7)] == target)
    )
    e = [base[(phase + j) % 127] for j in range(254)]
    ys = source_for_word(e, 243, 128, 115, 106)
    out["nested_GE"] = Case("nested_GE", e, ys, 243, 128, 115, F(ys[0] + 1))
    return out


def main():
    root = Path(__file__).resolve().parents[1] / "assets"
    data = cases()
    filters = separators = 0
    for filename in (
        "positive_difference.jsonl",
        "positive_rounding.jsonl",
        "positive_faces.jsonl",
        "nested_filters.jsonl",
        "higher_differences.jsonl",
        "higher_rounding.jsonl",
    ):
        for line in (root / filename).read_text().splitlines():
            row = json.loads(line)
            if "case" not in row:
                continue
            C = data[row["case"]]
            h, K = (row["h"], row["K"])
            if "factor" in row:
                factor = row["factor"]
            elif "d" in row:
                factor = [(-1) ** k * comb(row["d"], k) for k in range(row["d"] + 1)]
            else:
                factor = [1] + [0] * (row.get("p", 1) - 1) + [-1]
            degree = len(factor) - 1
            if "separator" in row:
                w = row["separator"]
                require("len(w) == K", len(w) == K)
                support = row.get(
                    "source_positive_support", list(range(h - degree + 1))
                )
                if "source_positive_support" in row:
                    actual_support = [
                        j
                        for j in range(h - degree + 1)
                        if sum(f * C.ys[h + 1 - j - k] for k, f in enumerate(factor))
                        > 0
                    ]
                    require(
                        "complete actual source-positive support",
                        support == actual_support,
                    )
                for j in support:
                    require(
                        "sum((w[n - h - 1] * sum((f * C.e[n - j - k] for k, f in enumerate(factor))) for n in range(h + 1, h + K + 1))) > 0",
                        sum(
                            (
                                w[n - h - 1]
                                * sum(
                                    (f * C.e[n - j - k] for k, f in enumerate(factor))
                                )
                                for n in range(h + 1, h + K + 1)
                            )
                        )
                        > 0,
                    )
                separators += 1
            if "beta" not in row:
                continue
            B = row["beta"]
            require(
                "len(B) == h + 1 and gcd(*B) == 1", len(B) == h + 1 and gcd(*B) == 1
            )
            coeff = []
            for j in range(h - degree + 1):
                coeff.append(
                    B[j]
                    - sum(
                        (factor[k] * coeff[j - k] for k in range(1, min(degree, j) + 1))
                    )
                )
            require(
                "min(coeff) >= 0 and max(coeff) > 0", min(coeff) >= 0 and max(coeff) > 0
            )
            if "unreduced_coefficients" in row:
                raw = row["unreduced_coefficients"]
                divisor = row["primitive_divisor"]
                require("complete recorded coefficient divisor", gcd(*raw) == divisor)
                require(
                    "recorded division recovers the primitive coefficients",
                    all(z % divisor == 0 for z in raw)
                    and [z // divisor for z in raw] == coeff,
                )
            check = [0] * (h + 1)
            for j, z in enumerate(coeff):
                for k, f in enumerate(factor):
                    check[j + k] += z * f
                if z:
                    require(
                        "sum((f * C.ys[h + 1 - j - k] for k, f in enumerate(factor))) > 0",
                        sum((f * C.ys[h + 1 - j - k] for k, f in enumerate(factor)))
                        > 0,
                    )
            require(
                "check == B and all((dot(z, B) == 0 for z in C.contact(h, K)))",
                check == B and all((dot(z, B) == 0 for z in C.contact(h, K))),
            )
            charge = F(dot(B, C.src(h)), C.b**K)
            require(
                "charge.denominator == 1 and charge > 0 and (C.q(B, h) > 0)",
                charge.denominator == 1 and charge > 0 and (C.q(B, h) > 0),
            )
            price = C.price(B, h, K)[0]
            require("price > charge", price > charge)
            if "charge" in row:
                require("charge == F(row['charge'])", charge == F(row["charge"]))
            if "exact_excess" in row:
                require(
                    "price - charge == F(row['exact_excess'])",
                    price - charge == F(row["exact_excess"]),
                )
            if "coefficient_mass" in row:
                require(
                    "sum(coeff) == row['coefficient_mass']",
                    sum(coeff) == row["coefficient_mass"],
                )
            if "mass" in row:
                require("sum(coeff) == row['mass']", sum(coeff) == row["mass"])
            filters += 1
    for filename in ("width_two_separator.jsonl", "width_three_separator.jsonl"):
        for line in (root / filename).read_text().splitlines():
            row = json.loads(line)
            if "word" not in row:
                continue
            e = row["word"]
            w = row["separator"]
            K = row["K"]
            h = len(e) - K - 1
            ys, actual = orbit(row["finite_GE_source"], 243, 128, 115, len(e))
            require(
                "actual == e and row['finite_GE_source'] % 115 == 106",
                actual == e and row["finite_GE_source"] % 115 == 106,
            )
            vals = [sum((w[i] * e[j + i] for i in range(K))) for j in range(1, h + 2)]
            require(
                "all((a < b for a, b in zip(vals, vals[1:])))",
                all((a < b for a, b in zip(vals, vals[1:]))),
            )
            for p in range(1, h + 1):
                for j in range(h - p + 1):
                    require(
                        "sum((w[i] * (e[h + 1 + i - j] - e[h + 1 + i - j - p]) for i in range(K))) > 0",
                        sum(
                            (
                                w[i] * (e[h + 1 + i - j] - e[h + 1 + i - j - p])
                                for i in range(K)
                            )
                        )
                        > 0,
                    )
            separators += 1
    require(
        "complete filter and separator coverage", filters == 68 and separators == 39
    )
    print(
        json.dumps(
            dict(
                positive_filters=filters,
                strict_separators=separators,
                numerical_optimizer_used=False,
                all_exact_checks_pass=True,
            )
        )
    )


if __name__ == "__main__":
    main()
