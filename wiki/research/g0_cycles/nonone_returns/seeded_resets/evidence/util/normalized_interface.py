"""Exact normalized interface-II covers at five live residual bits.

No finite bound on m or its 2-adic order is imposed by the certificate.
The finite classes are t modulo 16 and the odd part n modulo 32.
"""

from outputs import output_path
from fractions import Fraction
import json, sys
from paid_common import EDGES
from cylinders import cover, right_stop

EXPECTED = {
    1: (1, 5, 9, 11, 15, 19, 23, 25, 29, 31),
    3: (3, 5, 11, 13, 19, 21, 25, 27, 29, 31),
    5: (1, 7, 17, 19, 21, 23, 25, 27, 29, 31),
    7: (3, 5, 7, 11, 13, 17, 19, 21, 27, 29),
    9: (3, 7, 9, 13, 15, 17, 21, 25, 27, 31),
    11: (3, 5, 9, 11, 13, 15, 19, 21, 27, 29),
    13: (1, 3, 5, 7, 9, 11, 13, 15, 17, 23),
    15: (1, 3, 5, 11, 13, 19, 21, 23, 27, 29),
}


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def nu(x):
    need(x != 0, "nonzero valuation")
    return (x & -x).bit_length() - 1


def left_exit(x, p, k):
    w = []
    A = 0
    while k >= 2:
        numerator = (3 * x + 1) % 2**k
        if not numerator:
            if k >= 3:
                return {"word": w, "A": A, "phase": p, "bad_at_least": k}
            return None
        a = nu(numerator)
        if a >= 3 or a not in EDGES[p]:
            return {"word": w, "A": A, "phase": p, "bad_at_least": a}
        if k <= a:
            return None
        x = numerator // 2**a
        k -= a
        A += a
        w.append(a)
        p = EDGES[p][a]
    return None


def parameter_case(t, n, k=5, retain=False):
    # k=5: F_t=(3**(16*2**t)-1)/2**(t+6)=29 mod32 for every t>=0.
    need(k == 5, "declared five-bit domain")
    mod = 1 << k
    j = (t + 5) // 2
    aa = pow(3, j + 1, mod)
    vs = (29 * n) % mod
    outcomes = []
    live = []
    maxq = -100
    max_left = 0
    for v in range(1, mod, 2):
        x = (2 + aa * v) % mod
        lex = left_exit(x, 1, k)
        if lex is not None:
            max_left = max(max_left, len(lex["word"]) + 1)
            outcomes.append({"v": v, "side": "left", "exit": lex})
            continue
        diff = (v - vs) % mod
        if not diff:
            live.append(v)
            continue
        r = nu(diff)
        u = t + 7 + r
        if u % 2 == 0:
            Q = r - 1
            side = "right_even_gap"
            tail = None
        else:
            h = (u - 1) // 2
            if h % 2:
                Q = r
                side = "right_phase_T"
                tail = None
            else:
                P = k - r
                yy = (2 + pow(3, h + 2, 2**P) * (diff // 2**r)) % 2**P
                rex = left_exit(yy, 1, P)
                if rex is None:
                    live.append(v)
                    continue
                Q = 1 + r + rex["A"]
                side = "right_after_one"
                tail = rex
        maxq = max(maxq, Q)
        outcomes.append({"v": v, "side": side, "r": r, "Q": Q, "exit": tail})
    out = {
        "t_mod16": t,
        "n_mod32": n,
        "complete": not live,
        "unresolved_v": live,
        "max_Q": maxq,
        "max_left_rows_after_first_one": max_left,
    }
    if retain:
        out["residual_certificate"] = outcomes
    return out


def check_explicit_family():
    # The short proof covers n=1 mod32 and t=15 mod16, with no t upper bound.
    tests = []
    for t in (15, 31, 47, 63, 95, 127):
        for n in (1, 33, 65, 321):
            m = (1 << t) * n
            j = (t + 5) // 2
            e = 24 * m + 3
            c = cover(e, 2, 0, retain=True, max_depth=j + 12, cap=10000)
            need(c["complete"], ("original cylinder test", t, n))
            leaves = [l for l in c["certificate"] if l["word"].find("1") == j]
            need(
                sorted(
                    (
                        l["word"][j + 1 :],
                        l["A"] - 2 * j,
                        (l["r"] - 1) // 2 ** (2 * j + 1),
                    )
                    for l in leaves
                )
                == [("1", 2, 3), ("22", 5, 13)],
                ("normalized leaves", t, n),
            )
            need(
                all(
                    l["stop"]["tail"]
                    == [2] * (j + (1 if l["word"][j + 1 :] == "1" else 2))
                    for l in leaves
                ),
                ("right two return", t, n),
            )
            tests.append(
                {
                    "t": t,
                    "n": n,
                    "j": j,
                    "full_cover_nodes": c["nodes"],
                    "interface_leaves": len(leaves),
                }
            )
    return tests


def main():
    cases = [
        parameter_case(t, n, retain=True)
        for t in range(1, 16, 2)
        for n in range(1, 32, 2)
    ]
    closed = [c for c in cases if c["complete"]]
    need(
        [(c["t_mod16"], c["n_mod32"]) for c in closed]
        == [(t, n) for t, ns in EXPECTED.items() for n in ns],
        "complete published table",
    )
    need(
        all(
            c["max_Q"] <= 4 and c["max_left_rows_after_first_one"] <= 3 for c in closed
        ),
        "published uniform division prices",
    )
    need(parameter_case(15, 1)["complete"], "explicit family certificate")
    # Direct modular replay at remote valuation orders tests the parameter
    # stabilization, independently of the normalized formulas.
    modular = 0
    for t0 in range(1, 16, 2):
        for extra in (0, 1, 7, 31):
            t = t0 + 16 * extra
            for n0 in range(1, 32, 2):
                for extra_n in (0, 1, 7):
                    n = n0 + 32 * extra_n
                    m = n << t
                    P = t + 11
                    mod = 1 << P
                    G = pow(3, 16 * m, mod)
                    raw = (-15 * (G - 1) // 2 ** (t + 6) * pow(17 * G, -1, 32)) % 32
                    # G is reduced mod 2**(t+11), so quotient modulo32 is exact.
                    need(raw == 29 * n % 32, ("unit stabilization", t, n))
                    need(
                        pow(3, (t + 7) // 2, 32) == pow(3, (t0 + 7) // 2, 32),
                        "left unit period",
                    )
                    modular += 1
    direct = 0
    for cls in closed:
        for dt in (0, 16, 112):
            for dn in (0, 96):
                t = cls["t_mod16"] + dt
                n = cls["n_mod32"] + dn
                j = (t + 5) // 2
                m = n << t
                e = 24 * m + 3
                p = 0 if j % 2 == 0 else 3
                k = t + 11
                for decision in cls["residual_certificate"]:
                    v = decision["v"]
                    x = 1 + (1 << (t + 6)) * v
                    if decision["side"] == "left":
                        ex = left_exit(x, p, k)
                        need(ex is not None, ("direct original left failure", t, n, v))
                    else:
                        ex = right_stop(e, 2, x, k, details=True)
                        need(ex is not None, ("direct original right failure", t, n, v))
                        need(
                            sum(ex["tail"]) - 1 - 2 * j == decision["Q"],
                            ("direct original budget", t, n, v),
                        )
                    direct += 1
    out = {
        "direct_original_residue_tests": direct,
        "K": 5,
        "parameter_classes": cases,
        "closed_classes": [(c["t_mod16"], c["n_mod32"]) for c in closed],
        "open_classes": [
            (c["t_mod16"], c["n_mod32"]) for c in cases if not c["complete"]
        ],
        "modular_tests": modular,
        "explicit_family_tests": check_explicit_family(),
    }
    output_path("normalized_interface.json").write_text(
        json.dumps(out, indent=2) + "\n"
    )
    print(
        "complete normalized classes",
        len(closed),
        "of",
        len(cases),
        "modular tests",
        modular,
    )
    print(
        "closed by t",
        {t: [n for tt, n in out["closed_classes"] if tt == t] for t in range(1, 16, 2)},
    )
    print(
        "explicit all-m family tests",
        len(out["explicit_family_tests"]),
        "direct original residue tests",
        direct,
    )
    print(
        "max Q",
        max(c["max_Q"] for c in closed),
        "max early left rows",
        max(c["max_left_rows_after_first_one"] for c in closed),
    )


if __name__ == "__main__":
    main()
