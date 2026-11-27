"""All guarded literal fixtures and the first odd-moment repair test."""

from util.checks import require
import json
import math
from fractions import Fraction as F
from math import comb
from util.common import TMP, orbit, siegel

lit = json.loads((TMP / "filtered/literal_blocks.json").read_text())
literal = []
for bank in lit:
    a, b = (bank["a"], bank["b"])
    selected = []
    full = 0
    for w in bank["witnesses"]:
        y0 = w["normalized_y"]
        ys, e = orbit(y0, a, b, 1, 8)
        require(
            "literal_controls:19: e == w['code'] and len(e) == 8",
            e == w["code"] and len(e) == 8,
        )
        d = siegel(e, a, b, 1, 4, 3, ys)
        if d["window_full"]:
            full += 1
            require(
                "literal_controls:23: d['cap_bits'] is None or d['cap_bits'] < math.log2(y0)",
                F(*d["cap_exact"]) < y0,
            )
        if w["code"] == [0, 1, 1, 0, 1, 0, 0, 1]:
            selected.append(dict(y0=y0, **d))
    literal.append(
        dict(
            a=a,
            b=b,
            fixtures=len(bank["witnesses"]),
            h=4,
            K=3,
            full_rank_windows=full,
            selected=selected,
        )
    )
y0 = 2608289966896035103518189240573311
ys, e = orbit(y0, 243, 128, 115, 30)
require("literal_controls:31: len(e) == 18", len(e) == 18)
changes = []
for n in range(len(e) - 1):
    d1 = ys[n + 1] - ys[n]
    d2 = ys[n + 2] - 2 * ys[n + 1] + ys[n]
    require("literal_controls:36: d1 % 115 == 0", d1 % 115 == 0)
    require("literal_controls:37: d2 % 115 == 0", d2 % 115 == 0)
    if e[n + 1] != e[n]:
        require("literal_controls:39: d2 % 115 ** 2 != 0", d2 % 115**2 != 0)
        require(
            "literal_controls:40: (128 * (d2 // 115) - (e[n + 1] - e[n])) % 115 == 0",
            (128 * (d2 // 115) - (e[n + 1] - e[n])) % 115 == 0,
        )
        changes.append(
            dict(
                cut=n,
                digits=e[n : n + 2],
                first_difference=d1,
                second_difference=d2,
                second_difference_quotient_mod115=d2 // 115 % 115,
            )
        )
rows = json.loads((TMP / "filtered/prime_rows.json").read_text())
rec = next((z for z in rows if z["name"] == "GE_bin_root18"))["rows"][1]


def multiply(v, w):
    out = [0] * (len(v) + len(w) - 1)
    for i, x in enumerate(v):
        for j, y in enumerate(w):
            out[i + j] += x * y
    return out


def value(v, a, b):
    h = len(v) - 1
    return sum((z * b**i * a ** (h - i) for i, z in enumerate(v)))


common = []
for v in range(1, 9):
    G = [(-1) ** (v - j) * comb(v, j) for j in range(v + 1)]
    A, B = (multiply(rec["A"], G), multiply(rec["B"], G))
    p, q = (value(A, 243, 128), value(B, 243, 128))
    require(
        "literal_controls:61: p == (-115) ** v * rec['p'] and q == (-115) ** v * rec['q']",
        p == (-115) ** v * rec["p"] and q == (-115) ** v * rec["q"],
    )
    J = 115 * p + 243 * y0 * q
    require(
        "literal_controls:63: J == (-115) ** v * rec['actual_value']",
        J == (-115) ** v * rec["actual_value"],
    )
    common.append(
        dict(
            multiplicity=v,
            evaluated_factor=(-115) ** v,
            divided_value_unchanged=J // (-115) ** v == rec["actual_value"],
        )
    )
out = dict(
    literal_span=literal, odd_second_difference=changes, odd_common_factor=common
)
(TMP / "literal_and_odd_tests.json").write_text(json.dumps(out, indent=2))
print("literal", literal, flush=True)
print("odd moment counterexample", changes[0], flush=True)
print("common factor checks", len(common), flush=True)
