"""GE_bin dictionary, ordinary-source normalization, and coefficient first test."""

import json
from pathlib import Path

from flint import fmpz_mat
from util import boundary, module, pairs
from util.boundary import require

from .nonlinear import digits, ev

EVID = Path(__file__).resolve().parent.parent
ROOT = boundary.ROOT
BASE = boundary.BASE
HERE = EVID / "output" / "auxiliaries"


def literal(z, word, base=3):
    x, rem = divmod(z - 1, base - 2)
    require(rem == 0, "rem == 0")
    bits = []
    depths = []
    for d in word:
        require(
            boundary.vp((base - 2) * x + 1) == d, "boundary.vp((base - 2) * x + 1) == d"
        )
        for bit in [1] * d + [0]:
            depths.append(boundary.vp((base - 2) * x + 1))
            bits.append(x % 2)
            require(x % 2 == bit, "x % 2 == bit")
            x = (base * x + 1) // 2 if bit else x // 2
    return ((base - 2) * x + 1, bits, depths)


def balanced_test(name, code, a, b, A0, M, N=None):
    out = []
    for m in (8, 16, 24, 32, 40, 48, 64, 80, 96, 112, 128):
        if m > len(code):
            continue
        rows, ds, detc, steps = module.build(tuple(code[:m]))
        if ds != [m // 2, m // 2]:
            out.append({"m": m, "degrees": ds, "balanced": False})
            continue
        d = m // 2
        C = max((sum(map(abs, p)) for row in rows for p in row))
        V = [(ev(row[0], a, b, d), ev(row[1], a, b, d)) for row in rows]
        require(int(fmpz_mat(V).rank()) == 2, "int(fmpz_mat(V).rank()) == 2")
        if N is None:
            for p, q in V:
                require((A0 * q + M * p) % b**m == 0, "(A0 * q + M * p) % b ** m == 0")
        else:
            mod = b**m
            source = a * ((a - b) * boundary.source_mod(N, 0, 0, 0, mod) + 136) % mod
            for p, q in V:
                require(
                    (source * q + M * p) % mod == 0, "(source * q + M * p) % mod == 0"
                )
        out.append(
            {
                "m": m,
                "degrees": ds,
                "balanced": True,
                "C": C,
                "C_bits": C.bit_length(),
                "C_le_8m": C <= 8**m,
                "rows": rows,
                "evaluations": V,
                "determinant_content": detc,
            }
        )
    return {"name": name, "a": a, "b": b, "A0": A0, "M": M, "fixed_N": N, "tests": out}


def main():
    guard = []
    for z, word in ((92, (2, 3)), (680, (3, 2)), (3164, (2, 3))):
        end, bits, depths = literal(z, word)
        t, o, E = boundary.data(word)
        require(end == (3**o * z + E) // 2**t, "end == (3 ** o * z + E) // 2 ** t")
        require(
            bits == list(map(int, "1101110" if word == (2, 3) else "1110110")),
            "bits == list(map(int, '1101110' if word == (2, 3) else '1110110'))",
        )
        require(
            depths
            == ([2, 1, 0, 3, 2, 1, 0] if word == (2, 3) else [3, 2, 1, 0, 2, 1, 0]),
            "depths == ([2, 1, 0, 3, 2, 1, 0] if word == (2, 3) else [3, 2, 1, 0, 2, 1, 0])",
        )
        w = 115 * z + 136
        wend = 115 * end + 136
        eps = int(word == (2, 3))
        require(
            128 * wend == 243 * w + 4140 * eps, "128 * wend == 243 * w + 4140 * eps"
        )
        rec = {
            "start_z": z,
            "word": word,
            "endpoint_z": end,
            "bits": bits,
            "depths": depths,
        }
        if w % 36 == 0:
            y, yp = (w // 36, wend // 36)
            require(
                wend % 36 == 0 and y % 115 == 106 and (yp % 115 == 106),
                "wend % 36 == 0 and y % 115 == 106 and (yp % 115 == 106)",
            )
            require(
                y % 128 in (0, 127) and eps == -y % 128,
                "y % 128 in (0, 127) and eps == -y % 128",
            )
            require(128 * yp == 243 * y + 115 * eps, "128 * yp == 243 * y + 115 * eps")
            k = (y + eps) // 128
            require(
                y == 128 * k - eps and yp == 243 * k - eps,
                "y == 128 * k - eps and yp == 243 * k - eps",
            )
            rec.update(
                y=y,
                next_y=yp,
                next_residue=yp % 128,
                next_macro_possible=yp % 128 in (0, 127),
            )
        guard.append(rec)
    code, states, full = digits(3**4, 3, 2, 128)
    require(full, "full")
    for y, yp, e in zip(states, states[1:], code):
        k = (y + e) // 2
        require(
            y == 2 * k - e and yp == 3 * k - e, "y == 2 * k - e and yp == 3 * k - e"
        )
    z = 14743768
    for d in (3, 3, 2, 2):
        z, _, _ = literal(z, (d,), 5)
    end, bits, ds = literal(z, (2, 3), 5)
    a, b = (3125, 128)
    Q = a - b
    Delta = 300
    Ev = 264
    w = Q * z + Ev
    wp = Q * end + Ev
    require(w % Delta == wp % Delta == 0, "w % Delta == wp % Delta == 0")
    y, yp = (w // Delta, wp // Delta)
    require(
        b * yp == a * y + Q and y % 128 == 127, "b * yp == a * y + Q and y % 128 == 127"
    )
    quinary = {
        "root": 14743768,
        "actual_start_cut": 4,
        "z": z,
        "end_z": end,
        "y": y,
        "next_y": yp,
        "a": a,
        "b": b,
        "Q": Q,
        "Delta": Delta,
        "bits": bits,
        "depths": ds,
    }
    tests = [balanced_test("T1_power_5", code, 3, 2, 3**5, 1)]
    sources = json.loads((EVID / "assets/positive_pairs.json").read_text())[
        "fixed_sources"
    ]
    for src in sources:
        if src["name"] not in ("lcg_1", "Thue_Morse") or src["alphabet"] != [
            [2, 3],
            [3, 2],
        ]:
            continue
        N = src["fixed_N"]
        code = tuple(map(int, src["code"]))
        word = sum(((2, 3) if bit else (3, 2) for bit in code), ())
        pairs.certify_source(N, word)
        tests.append(balanced_test(src["name"], code, 243, 128, None, 4140, N))
    require(len(tests) == 3, "len(tests) == 3")
    powers = [boundary.power_test(N) for N in (122420, 5334230, 1215047510, 121428230)]
    native = boundary.controls()
    out = {
        "literal_dictionary": guard,
        "quinary_normalization": quinary,
        "signed_zero_centre": (9 - 8) * 4 - 4,
        "balanced_first_tests": tests,
        "mandatory_original_powers": powers,
        "native_controls": native,
    }
    require(out["signed_zero_centre"] == 0, "out['signed_zero_centre'] == 0")
    (HERE / "binary_macros.json").write_text(json.dumps(out, indent=2) + "\n")
