"""Literal ordinary tests of the progression cover and a relaxed-word obstruction."""

from outputs import output_path
from fractions import Fraction
import json, sys
from cylinders import cover
from paid_common import EDGES
from division_window import lift, nu, require


def native_cases():
    out = []
    rows = 0
    # Both phases include genuine first-one interfaces and their nearby exits.
    for m in (2, 4, 8, 20, 66, 132, 194, 388):
        for p in (0, 3):
            e = 24 * m + 3
            c = cover(e, 2, p, retain=True, max_depth=80)
            require(c["complete"], "literal cover completeness")
            for leaf in c["certificate"]:
                w = list(map(int, leaf["word"]))
                phase = p
                for a in w:
                    phase = EDGES[phase][a]
                total = leaf["stop"]["rows"]
                while len(w) < total:
                    a = (1, 1, 2, 2)[phase]
                    w.append(a)
                    phase = EDGES[phase][a]
                X = lift(w)
                M = (2 * (1 << e) + 103) // 17
                Y = (1 << e) * X - M
                sx = (4 * X - 1) // 3
                sl = (3 * (1 << e) - 143) // 17
                sy = (1 << e) * sx + sl
                require(
                    sx > 0 and sy > 0 and X % 3 == 1 and sl > 0 and 3 * sl + 1 < 1 << e,
                    "ordinary positive seed",
                )
                require(
                    nu(3 * sx + 1) == nu(3 * sy + 1) == 2 and (3 * sy + 1) // 4 == Y,
                    "seed crossing",
                )
                x, y, d, lp, rp = X, Y, e, p, 3
                A = B = 0
                right = []
                for t in range(total):
                    a = nu(3 * x + 1)
                    b = nu(3 * y + 1)
                    require(
                        a == w[t] and a in EDGES[lp] and b in EDGES[rp],
                        ("native pair", m, p, leaf["word"], t, a, b),
                    )
                    x = (3 * x + 1) >> a
                    y = (3 * y + 1) >> b
                    numerator = 3 * M + (1 << d) - 1
                    require(numerator % 2**b == 0, "integer carry")
                    M = numerator >> b
                    d += a - b
                    A += a
                    B += b
                    require(
                        d > 0 and y == (1 << d) * x - M and 0 < M < 1 << (2 * d),
                        "literal confinement",
                    )
                    lp, rp = EDGES[lp][a], EDGES[rp][b]
                    right.append(b)
                    rows += 1
                nxt = nu(3 * y + 1)
                require(
                    nxt not in EDGES[rp],
                    ("literal forced failure", m, p, leaf["word"], nxt, rp),
                )
                require(
                    right[16 * m + 1 :] == leaf["stop"]["tail"], "literal seam tail"
                )
                out.append(
                    {
                        "m": m,
                        "p": p,
                        "leaf": leaf["word"],
                        "rows": total,
                        "A": A,
                        "B": B,
                        "ending_d": d,
                        "next_right_exponent": nxt,
                        "endpoint_phase": rp,
                        "left_extension": "pure R2 from the leaf phase",
                        "ordinary_lift": "least positive exact word cylinder with X=1 mod3",
                    }
                )
    return {"cases": out, "native_rows": rows}


def relaxation_case(e=51):
    # A genuine seed has left phase T/right B, L=1, with a (2,2)
    # crossing. Its negative entrance is (e, 2**(e-2)-1, B,T).
    d = e
    M = Fraction((1 << (e - 2)) - 1)
    alpha = (1, 1, 2, 2)
    first_noninteger = None
    first_face = None
    history = []
    for t in range(1, 2 * e + 1):
        a = alpha[(t - 1) % 4]
        b = 2
        M = (3 * M + (1 << d) - 1) / 4
        d += a - b
        if first_noninteger is None and (M.denominator != 1 or M.numerator % 2 != 1):
            first_noninteger = t
        if d > 0 and M >= 1 << (2 * d):
            first_face = {
                "row": t,
                "d": d,
                "M_numerator": M.numerator,
                "M_denominator": M.denominator,
            }
            break
        if d <= 0:
            break
    require(first_noninteger == (e - 1) // 2, "exact ordinary budget exhaustion")
    require(
        first_face is not None and first_face["row"] > first_noninteger,
        "relaxed counterexample",
    )
    return {
        "e": e,
        "entrance_M": (1 << (e - 2)) - 1,
        "left": "(1122)^infinity",
        "right": "2^infinity",
        "first_nonordinary_row": first_noninteger,
        "first_formal_face": first_face,
    }


def low_debt_witness():
    x, y = 7, 25
    M = 3
    d = 2
    word = []
    for a, b in ((1, 2), (1, 1)):
        require(nu(3 * x + 1) == a and nu(3 * y + 1) == b, "small ordinary exponents")
        x = (3 * x + 1) >> a
        y = (3 * y + 1) >> b
        M = (3 * M + (1 << d) - 1) >> b
        d += a - b
        require(y == (1 << d) * x - M, "small ordinary identity")
        word.append((a, b, x, y, d, M))
    require(d == 1 and M == 5 and M > 1 << (2 * d), "small strong-subcone exit")
    return {"input": [7, 25], "initial_state": [2, 3, 0, 3], "rows": word}


if __name__ == "__main__":
    result = native_cases()
    result["relaxed_word"] = relaxation_case()
    result["small_counterexample"] = low_debt_witness()
    output_path("ordinary_paid_lifts.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(
        "ordinary lifted cases",
        len(result["cases"]),
        "native rows",
        result["native_rows"],
    )
    print("relaxed count obstruction", result["relaxed_word"])
    print("small strong-subcone counterexample", result["small_counterexample"])
