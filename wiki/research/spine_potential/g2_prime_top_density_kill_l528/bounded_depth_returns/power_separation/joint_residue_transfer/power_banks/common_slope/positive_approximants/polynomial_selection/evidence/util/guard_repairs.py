"""Literal guards, native controls, exact arithmetic scope of ADVANCE."""

import json
from fractions import Fraction as F
from pathlib import Path

from util import boundary, controls, module
from util.boundary import require

from .nonlinear import conv, digits

EVID = Path(__file__).resolve().parent.parent
ROOT = boundary.ROOT
BASE = boundary.BASE
HERE = EVID / "output" / "auxiliaries"


def macro_guards(u, v):
    t, o, Eu = boundary.data(u)
    _, _, Ev = boundary.data(v)
    a, b = (3**o, 2**t)
    Q = a - b
    M = Q * (Eu - Ev)
    bad = []
    good = 0
    for z in range(1, 8 * b):
        for word, E in ((u, Eu), (v, Ev)):
            if (a * z + E) % b:
                continue
            y = (a * z + E) // b
            cur = z
            literal = True
            for d in word:
                if boundary.vp(cur) != d:
                    literal = False
                    break
                num = 3**d * cur + 2**d
                if num % 2 ** (d + 1):
                    literal = False
                    break
                cur = num // 2 ** (d + 1)
            if not literal:
                bad.append(
                    {
                        "z": z,
                        "word": word,
                        "endpoint": y,
                        "departure_depth": boundary.vp(z),
                    }
                )
            else:
                good += 1
    return {
        "u": u,
        "v": v,
        "a": a,
        "b": b,
        "M": M,
        "integral_but_bad_guard_count": len(bad),
        "example": bad[:1],
        "literal_count": good,
        "all_intermediates_forced_if_final_integral": not bad,
    }


def mixed_control(m):
    w = 1
    states = [w]
    A = B = 1
    E = 0
    rows = []
    for j in range(m):
        a, b = (3, 2) if j % 2 == 0 else (3, 4)
        e = -a * w % b
        w = (a * w + e) // b
        E = a * E + e * B
        A *= a
        B *= b
        require(B * w == A + E, "B * w == A + E")
        modulus = B
        r = E * pow(A, -1, modulus) % modulus
        require((r + 1) % modulus == 0, "(r + 1) % modulus == 0")
        rows.append(
            {"a": a, "b": b, "e": e, "A": A, "B": B, "E": E, "source_residue": r}
        )
        states.append(w)
    require(
        all((states[j + 2] > states[j] for j in range(0, m - 1, 2))),
        "all((states[j + 2] > states[j] for j in range(0, m - 1, 2)))",
    )
    return {"states": states, "rows": rows}


def main():
    out = {}
    out["macro_guard_checks"] = [
        macro_guards(u, v)
        for u, v in (((2, 3), (3, 2)), ((2, 2, 3), (2, 3, 2)), ((2, 3, 3), (3, 2, 3)))
    ]
    endpoints = []
    for u, v in (((2, 3), (3, 2)), ((2, 2, 3), (2, 3, 2)), ((2, 3, 3), (3, 2, 3))):
        t, o, E = boundary.data(u)
        a, b = (3**o, 2**t)
        for z in range(1, 2 * b):
            if (a * z + E) % b == 0:
                y = (a * z + E) // b
                if not boundary.in_D(y):
                    endpoints.append(
                        {
                            "word": u,
                            "z": z,
                            "endpoint": y,
                            "endpoint_depth": boundary.vp(y),
                        }
                    )
                    break
    out["missing_terminal_guard"] = endpoints
    code, states, full = digits(1, 3, 2, 120)
    square = conv(code, code, 120)
    dilation = [code[j // 2] if j % 2 == 0 else 0 for j in range(120)]
    out["dilation"] = {}
    for a, b in ((3, 2), (9, 4)):
        modulus = 2**100
        gap = (
            sum(
                (
                    (square[j] - dilation[j]) * pow(b, j, modulus) * pow(a, -j, modulus)
                    for j in range(120)
                )
            )
            % modulus
        )
        out["dilation"][f"{b}/{a}"] = {
            "v2_difference": boundary.vp(gap),
            "first_nonzero_coefficient": next(
                (j for j, c in enumerate(square) if c != dilation[j])
            ),
        }
    out["mixed"] = mixed_control(40)
    out["controls"] = controls.actual_controls()
    out["original_powers"] = [
        boundary.power_test(N) for N in (122420, 5334230, 1215047510, 121428230)
    ]
    out["native_replay"] = boundary.controls()
    out["T1_module"] = []
    for m in (40, 80, 120):
        _, ds, c, steps = module.build(tuple(code[:m]))
        d = (55 * m + 99) // 100
        out["T1_module"].append(
            {
                "m": m,
                "d": d,
                "degrees": ds,
                "evaluation_rank": sum((z <= d for z in ds)),
            }
        )
    arcs = []
    for u, v in (((2, 3), (3, 2)), ((2, 2, 3), (2, 3, 2)), ((2, 3, 3), (3, 2, 3))):
        t, o, Eu = boundary.data(u)
        _, _, Ev = boundary.data(v)
        a, b = (3**o, 2**t)
        Q = a - b
        Delta = Eu - Ev
        M = Q * Delta
        rstar = -M * pow(a, -1, b) % b
        arcs.append(
            {
                "u": u,
                "v": v,
                "width_each": str(F(Delta, b)),
                "rstar": rstar,
                "nominal_two_arc_length": str(F(2 * Delta, b)),
                "one_interval_z_width": str(F(Delta, Q)),
                "one_interval_z_left": str(F(Ev, Q)),
            }
        )
    out["arcs"] = arcs
    (HERE / "guard_repairs.json").write_text(json.dumps(out, indent=2) + "\n")
