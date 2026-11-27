"""Diagonal-support certificate at mandatory roots, banks and native controls.

The truncation polynomial is deliberately elementary: its exact recovery of
the affine identity is recorded, not counted as additional separation.
"""

import importlib.util
import json
import sys
from pathlib import Path

from util import boundary
from util.boundary import require

EVID = Path(__file__).resolve().parent.parent
ROOT = boundary.ROOT
BASE = boundary.BASE
HERE = EVID / "output" / "auxiliaries"
sys.set_int_max_str_digits(0)

ALPH = (((2, 3), (3, 2)), ((2, 2, 3), (2, 3, 2)), ((2, 3, 3), (3, 2, 3)))


def longest(word, u, v):
    best = (0, 0, ())
    for start in range(len(word)):
        at = start
        code = []
        while tuple(word[at : at + len(u)]) in (u, v):
            code.append(int(tuple(word[at : at + len(u)]) == u))
            at += len(u)
        best = max(best, (len(code), start, tuple(code)))
    return best


def bank_identity(word, u, v, start, code):
    S, O, B = boundary.data(word[:start])
    t, o, Eu = boundary.data(u)
    _, _, Ev = boundary.data(v)
    a, b = (3**o, 2**t)
    Q = a - b
    M = Q * (Eu - Ev)
    D = a * (Q * (22 * B - 7 * 3**O) + 22 * Ev * 2**S)
    E = 22 * 2**S * M
    rows = []
    for m in sorted(set((1, len(code)))):
        subword = sum((u if bit else v for bit in code[:m]), ())
        require(
            tuple(word[start : start + m * len(u)]) == subword,
            "tuple(word[start:start + m * len(u)]) == subword",
        )
        St, Ot, Bt = boundary.data(word[:start] + subword)
        require(
            St == S + t * m and Ot == O + o * m, "St == S + t * m and Ot == O + o * m"
        )
        Fnum = sum((e * b**j * a ** (m - 1 - j) for j, e in enumerate(code[:m])))
        lhs = a ** (m - 1) * D + E * Fnum
        rhs = Q * (22 * Bt - 7 * 3**Ot) + 22 * Ev * 2**St
        require(lhs == rhs, "lhs == rhs")
        rows.append(
            {
                "m": m,
                "code": code[:m],
                "constant_identity": lhs,
                "end_S": St,
                "end_O": Ot,
                "end_B": Bt,
            }
        )
    return {
        "S": S,
        "O": O,
        "B": B,
        "a": a,
        "b": b,
        "Q": Q,
        "M": M,
        "Ev": Ev,
        "D": D,
        "E": E,
        "c0_power": 7 * Q,
        "nu_shift": O + o,
        "rows": rows,
    }


def powers():
    out = []
    for N in (122420, 5334230, 1215047510, 121428230):
        root = boundary.power_test(N)
        word = tuple(map(int, root["word"]))
        for u, v in ALPH:
            m, start, code = longest(word, u, v)
            rec = {"N": N, "alphabet": [u, v], "start_cut": start, "macros": m}
            if m:
                bank = bank_identity(word, u, v, start, code)
                for r in bank["rows"]:
                    mod = bank["b"] ** r["m"]
                    a = bank["a"]
                    b = bank["b"]
                    fv = (
                        sum(
                            (
                                e * b**j * pow(a, -j, mod)
                                for j, e in enumerate(r["code"])
                            )
                        )
                        % mod
                    )
                    require(
                        (
                            bank["D"]
                            + bank["E"] * fv
                            + bank["c0_power"] * pow(3, N + bank["nu_shift"], mod)
                        )
                        % mod
                        == 0,
                        "(bank['D'] + bank['E'] * fv + bank['c0_power'] * pow(3, N + bank['nu_shift'], mod)) % mod == 0",
                    )
                    end = boundary.source_mod(
                        N, r["end_S"], r["end_O"], r["end_B"], 256
                    )
                    require(end % 16 in (4, 8, 12), "end % 16 in (4, 8, 12)")
                rec["bank"] = bank
                rec["identity"] = "J=-22*2^S*b^m*w_m; unchanged original 3^N"
            out.append(rec)
    return out


def nonpowers():
    out = []
    for name in ("weak_fake", "strong_fake"):
        obj = json.loads(
            (BASE / f"terminal_bank/evidence/assets/{name}.json").read_text()
        )
        U = int(obj["U_hex"], 16)
        z0, rem = divmod(7 * (U - 1), 22)
        require(rem == 0, "rem == 0")
        word = tuple(map(int, obj["word"][:128]))
        anchors = [z0]
        for d in word:
            require(boundary.vp(anchors[-1]) == d, "boundary.vp(anchors[-1]) == d")
            anchors.append((3**d * anchors[-1] + 2**d) // 2 ** (d + 1))
        for u, v in ALPH:
            m, start, code = longest(word, u, v)
            require(m, "m")
            bank = bank_identity(word, u, v, start, code)
            s = boundary.vp(U, 3)
            nu = bank["nu_shift"] + s
            c0 = bank["c0_power"] * (U // 3**s)
            for r in bank["rows"]:
                m = r["m"]
                a = bank["a"]
                b = bank["b"]
                Q = bank["Q"]
                Ev = bank["Ev"]
                Fnum = sum(
                    (e * b**j * a ** (m - 1 - j) for j, e in enumerate(r["code"]))
                )
                J = -(a ** (m - 1)) * (c0 * 3**nu + bank["D"]) - bank["E"] * Fnum
                wend = Q * anchors[start + m * len(u)] + Ev
                require(
                    J == -22 * 2 ** bank["S"] * b**m * wend and J % b**m == 0,
                    "J == -22 * 2 ** bank['S'] * b ** m * wend and J % b ** m == 0",
                )
                paid = (
                    a ** (m - 1) * (c0 * 3**nu + abs(bank["D"])) + abs(bank["E"]) * Fnum
                )
                require(paid >= abs(J) >= b**m, "paid >= abs(J) >= b ** m")
                r.update(J=J, paid=paid, full_c0=c0, nu=nu)
            out.append(
                {
                    "name": name,
                    "original_U_hex": obj["U_hex"],
                    "alphabet": [u, v],
                    "start_cut": start,
                    "bank": bank,
                }
            )
    return out


def direct(z, code, u, v, base=3):
    t, o, Eu = boundary.data(u, base)
    _, _, Ev = boundary.data(v, base)
    a, b = (base**o, 2**t)
    Q = a - b
    M = Q * (Eu - Ev)
    A0 = a * (Q * z + Ev)
    nu = boundary.vp(A0, base)
    c0 = A0 // base**nu
    y = z
    checks = []
    for m, bit in enumerate(code, 1):
        for d in u if bit else v:
            require(boundary.vp(y) == d, "boundary.vp(y) == d")
            y = (base**d * y + 2**d) // 2 ** (d + 1)
        Fnum = sum((e * b**j * a ** (m - 1 - j) for j, e in enumerate(code[:m])))
        J = -(a ** (m - 1)) * A0 - M * Fnum
        require(
            J == -(b**m) * (Q * y + Ev) and J % b**m == 0,
            "J == -b ** m * (Q * y + Ev) and J % b ** m == 0",
        )
        paid = a ** (m - 1) * A0 + M * Fnum
        require(paid == abs(J) >= b**m, "paid == abs(J) >= b ** m")
        checks.append({"m": m, "J": J, "paid": paid, "endpoint": y})
    return {"a": a, "b": b, "A0": A0, "M": M, "nu": nu, "c0": c0, "checks": checks}


def periodic():
    spec = importlib.util.spec_from_file_location(
        "cuts", BASE / "power_separation/joint_residue_transfer/evidence/util/cuts.py"
    )
    cuts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cuts)
    out = []
    for past, n, C in (
        ((2, 3), 58, 68),
        ((2, 3), 59, 76),
        ((2, 2, 3), 151, 268),
        ((2, 2, 3), 149, 352),
        ((2, 2, 3), 213, 940),
        ((2, 3, 3), 33, 2512),
        ((2, 3, 3), 37, 2044),
    ):
        rec, z0 = cuts.periodic_fixture(past, n, C)
        word = tuple(map(int, rec["future_word"]))
        anchors = [z0]
        for d in word:
            require(boundary.vp(anchors[-1]) == d, "boundary.vp(anchors[-1]) == d")
            anchors.append((3**d * anchors[-1] + 2**d) // 2 ** (d + 1))
        tests = []
        for u, v in ALPH:
            m, start, code = longest(word, u, v)
            if m:
                tests.append(
                    {
                        "alphabet": [u, v],
                        "start_cut": start,
                        "certificate": direct(anchors[start], code, u, v),
                    }
                )
        out.append(
            {
                "past": past,
                "n": n,
                "C": C,
                "original_endpoint": z0,
                "guards": [rec[k] for k in ("s", "d", "kappa", "delta", "e")],
                "future_word": word,
                "macro_tests": tests,
            }
        )
    return out


def main():
    z = 14743768
    for d in (3, 3, 2, 2):
        require(boundary.vp(z) == d, "boundary.vp(z) == d")
        z = (5**d * z + 2**d) // 2 ** (d + 1)
    out = {
        "powers": powers(),
        "nonpowers": nonpowers(),
        "periodic": periodic(),
        "quinary": {
            "root": 14743768,
            "actual_start_cut": 4,
            "certificate": direct(z, (1,), (2, 3), (3, 2), 5),
        },
        "signed_cycle": {"z": 4, "centre": 0, "positive_source_hypothesis": False},
    }
    (HERE / "bank_controls.json").write_text(json.dumps(out, indent=2) + "\n")
