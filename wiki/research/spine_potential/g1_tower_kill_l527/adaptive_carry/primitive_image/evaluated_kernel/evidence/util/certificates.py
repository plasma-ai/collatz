"""Check minima, full image membership, roots and original source valuations."""
from fractions import Fraction as F
from math import gcd

from exact import require
from guarded import gauss, lift_back, odd_saturated_guard_basis, pull, v2
from minimum_check import certified
from source_check import verify_forms


def model_base(row):
    N, D = row["N"], row["D"]
    c = N - 2
    e = lambda k: k * (k + 1) // 2 + (k // 2) * ((k + 1) // 2)
    P = (N + c + 1) * (D + 1) + (c + 1) * e(c + 1) - c * e(c)
    Q, R = 1 << P, 1
    for j in range(1, c // 2 + 1):
        R *= 3 ** (3 * j) - 2 ** (3 * j)
    k = (3 ** (D + 4) * pow(R, -1, Q)) % Q
    local = [[3 ** 4, R * k], [0, R * Q]]
    require(row["P"] == P and row["source"] == (1 << D) - 1,
            "model exact parameters")
    require(row["not_a_p2_image"], "synthetic model domain")
    return pull(local, D, empty=True)


def run(images, rows):
    cases = {(r["family"], r["N"], r["D"]): r for r in images}
    require(len(cases) == len(images) == 22, "exact finite image domain")
    stats = dict(minima=0, odd_lifts=0, formal_forms=0,
                 local_positive_integer_roots=0,
                 original_positive_rational_roots=0,
                 original_positive_integer_roots=0,
                 raw_guard_unavailable=0)
    expected = {(kind, n, d) for kind, n, d in cases}
    expected |= {(kind + "_odd_saturated", n, d) for kind, n, d in cases}
    expected |= {(kind, n, 4) for kind in
                 ("synthetic_positive_pin", "synthetic_positive_pin_odd_saturated")
                 for n in (8, 16, 24, 32)}
    require({(r["kind"], r["N"], r["D"]) for r in rows} == expected
            and len(rows) == len(expected), "complete certificate grid")

    for row in rows:
        kind, N, D = row["kind"], row["N"], row["D"]
        model = kind.startswith("synthetic")
        saturated = kind.endswith("_odd_saturated")
        family = kind.removesuffix("_odd_saturated")
        if model:
            base = model_base(row)
        else:
            item = cases[(family, N, D)]
            local = [[int(x) for x in r] for r in item["image_hnf"]]
            base = pull(local, D, family=family)
        if row.get("raw_guard_unavailable"):
            require(not any(r[1] % 3 for r in base), "raw guard actually unavailable")
            stats["raw_guard_unavailable"] += 1
            continue
        chosen_basis = odd_saturated_guard_basis(base)[0] if saturated else base
        cert = row["certificate"]
        coordinates = cert["unimodular_rows"]
        rebuilt = [[c[0] * chosen_basis[0][j] + c[1] * chosen_basis[1][j]
                    for j in (0, 1)] for c in coordinates]
        require(rebuilt == [[int(x) for x in r] for r in cert["reduced_basis"]],
                "minimum basis is the specified complete lattice")
        certified(row)
        stats["minima"] += 1
        candidate = [int(x) for x in row["vector"]]
        if saturated:
            m, co = lift_back(candidate, base)
            if not model:
                determinant = abs(base[0][0] * base[1][1] - base[0][1] * base[1][0])
                require(row["dyadic_index_exponent"] == v2(determinant),
                        "raw determinant cutoff retained separately")
            require(m == int(row["odd_lift_multiplier"])
                    and co == [int(x) for x in row["original_image_coordinates"]],
                    "least odd lift with exact coordinates")
            require(base == [[int(x) for x in r] for r in row["original_image_basis"]],
                    "lift basis is the actual original image")
            stats["odd_lifts"] += 1
        if model:
            a, b = [x // gcd(*candidate) for x in candidate]
            M = row["source"]
            require([a, b] == [int(x) for x in row["primitive_form"]],
                    "model full primitive content")
            require(a % 3 == 0 and b % 3 != 0 and a * M + b != 0,
                    "model nonzero integer guard")
            require(v2(a * M + b) == row["valuation"]
                    and (abs(a) + abs(b)).bit_length() == row["height_bits"],
                    "model value and literal height")
            require(row["surplus_bits"] == row["valuation"] - row["height_bits"] == 3,
                    "model bounded guarded surplus")
            if not saturated:
                shortest = gauss(base)[0]
                require(shortest == [int(x) for x in row["shortest_unrestricted"]]
                        and shortest[0] * M + shortest[1] == 0,
                        "model unrestricted zero direction")
            continue

        form = row["form"]
        verify_forms(dict(D=D, family=family, forms=[form]))
        U, V = int(form["U"]), int(form["V"])
        original = form["original"]
        A, B = int(original["A"]), int(original["B"])
        require([x // gcd(*candidate) for x in candidate] == [A, B],
                "minimum vector gives the stated original primitive form")
        # Also reconstruct the local lift, not only its direction after pullback.
        co = ([int(x) for x in row["original_image_coordinates"]] if saturated
              else [int(x) for x in row["coordinates"]])
        uv = [co[0] * local[0][j] + co[1] * local[1][j] for j in (0, 1)]
        require([x // gcd(*uv) for x in uv] == [U, V], "local full lift content")
        local_root = F(V, 3 ** D * U) if U else None
        original_root = F(-B, A) if A else None
        require((str(local_root) if local_root is not None else None)
                == form["local_bank_root"], "local rational root retained")
        require((str(original_root) if original_root is not None else None)
                == original["root"], "original rational root retained")
        lp = bool(local_root is not None and local_root > 0 and local_root.denominator == 1)
        op = bool(original_root is not None and original_root > 0 and original_root.denominator == 1)
        require(lp == form["local_root_admissible"]
                and op == original["root_is_positive_integer"], "both integer-root flags")
        require(A % 3 == 0 and B % 3 != 0 and not op, "original integer-root exclusion")
        stats["formal_forms"] += 1
        stats["local_positive_integer_roots"] += int(lp)
        stats["original_positive_integer_roots"] += int(op)
        stats["original_positive_rational_roots"] += int(original_root is not None and original_root > 0)
    require(stats == dict(minima=50, odd_lifts=26, formal_forms=42,
                         local_positive_integer_roots=0,
                         original_positive_rational_roots=23,
                         original_positive_integer_roots=0,
                         raw_guard_unavailable=2), "exact certificate coverage")
    tables = [
        ("p2", 40, (8, 16, 32, 48), (198, 662, 1923, 3625)),
        ("p2", 80, (8, 16, 32, 48), (36, 827, 2737, 5074)),
        ("p2_odd_saturated", 40, (8, 16, 32, 48), (641, 1161, 2631, 4681)),
        ("p2_odd_saturated", 80, (8, 16, 32, 48), (1759, 2601, 4710, 7401)),
        ("tm12_odd_saturated", 22, (8, 16, 24), (313, 697, 1211)),
        ("tm20_odd_saturated", 34, (8, 16, 24), (524, 996, 1621)),
        ("tm40_odd_saturated", 64, (8, 16, 24), (1257, 1967, 2837)),
        ("burst0_odd_saturated", 16, (24, 48), (71, 149)),
        ("burst4_odd_saturated", 20, (16, 32, 48), (25, 72, 232)),
        ("burst4", 20, (16, 32, 48), (-200, -154, 87)),
    ]
    keyed = {(r["kind"], r["N"], r["D"]): r for r in rows}
    for kind, D, orders, expected in tables:
        original = [keyed[kind, N, D]["form"]["original"] for N in orders]
        require(tuple(r["valuation"] - r["height_bits"] for r in original) == expected,
                "finite surplus table " + kind)
    return stats
