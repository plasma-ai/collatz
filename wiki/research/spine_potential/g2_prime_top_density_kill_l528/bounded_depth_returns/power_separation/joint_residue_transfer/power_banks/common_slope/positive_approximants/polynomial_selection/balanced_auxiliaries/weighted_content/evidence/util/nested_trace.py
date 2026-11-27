"""Two nested trace-prefix stages on one guarded finite GE source.

The infinite nesting proof is symbolic; this test never asserts an ordinary
extension past the 254 digits actually guarded by the one source below.
"""

from util.checks import require
import json
import math
from fractions import Fraction as F
from math import gcd
from flint import fmpz_mat
from util.common import TMP, H, orbit
from util.exterior import content
from util.weighted_basis import price

traces = json.loads((TMP / "trace_content.json").read_text())
base = next((row for row in traces if row["m"] == 7))["word"]
small = [0, 1, 1] * 2
target = small + [1]
phases = [i for i in range(127) if [base[(i + j) % 127] for j in range(7)] == target]
require("nested_trace:22: len(phases) == 1", len(phases) == 1)
phase = phases[0]
e = [base[(phase + j) % 127] for j in range(254)]
require("nested_trace:25: e[:6] == small", e[:6] == small)
a, b, M = (243, 128, 115)
L = len(e)
modulus = b**L
forcing = sum((d * a ** (L - 1 - j) * b**j for j, d in enumerate(e)))
residue = -M * forcing * pow(a, -L, modulus) % modulus
y0 = residue + modulus * ((106 - residue) * pow(modulus, -1, 115) % 115)
require("nested_trace:32: y0 > 0", y0 > 0)
ys, actual = orbit(y0, a, b, M, L)
require(
    "nested_trace:34: actual == e and len(ys) == L + 1",
    actual == e and len(ys) == L + 1,
)
u = (36 * y0 - 136) // 115 - 1
u0 = u
for j, d in enumerate(e):
    for bit in map(int, "1101110" if d else "1110110"):
        require("nested_trace:39: u % 2 == bit", u % 2 == bit)
        u = (3 * u + 1) // 2 if bit else u // 2
    require(
        "nested_trace:41: 115 * (u + 1) == 36 * ys[j + 1] - 136",
        115 * (u + 1) == 36 * ys[j + 1] - 136,
    )
rows = []
for m, h in ((2, 2), (7, 126)):
    D = [[e[h + 1 + j - i] for i in range(h + 1)] for j in range(h)]
    require("nested_trace:45: H(e, h + 1, 0) % 3", H(e, h + 1, 0) % 3)
    null, dim = fmpz_mat(D).nullspace()
    require("nested_trace:47: dim == 1", dim == 1)
    beta = [int(null[i, 0]) for i in range(h + 1)]
    gg = gcd(*beta)
    beta = [z // gg for z in beta]
    require(
        "nested_trace:51: all((abs(z) == 1 for z in beta))",
        all((abs(z) == 1 for z in beta)),
    )
    g = content(D)
    require(
        "nested_trace:53: g == 2 ** ((m - 2) * h // 2)", g == 2 ** ((m - 2) * h // 2)
    )
    ell = next(
        (
            k
            for k in range(2 * h + 1, L)
            if sum((z * e[k - i] for i, z in enumerate(beta)))
        )
    )
    require("nested_trace:55: ell == 2 * h + 1", ell == 2 * h + 1)
    S = sum((z * ys[h + 1 - i] for i, z in enumerate(beta)))
    require(
        "nested_trace:57: S % 3 and S % b ** h == 0 and S",
        S % 3 and S % b**h == 0 and S,
    )
    total, value, tail, norm, q = price(beta, a, b, M, h, h, F(y0 + 1))
    require(
        "nested_trace:59: total >= F(abs(S), b ** h) and total >= 1",
        total >= F(abs(S), b**h) and total >= 1,
    )
    rows.append(
        dict(
            m=m,
            h=h,
            ell=ell,
            full_content=g,
            B=beta,
            S=S,
            source_charge=S // b**h,
            source_price_bits=math.log2(total.numerator) - math.log2(total.denominator),
        )
    )
out = dict(
    first_stage_bits=small,
    second_stage_initial_bits=target,
    second_stage_phase=phase,
    full_code=e,
    finite_GE_y0=y0,
    finite_literal_u0=u0,
    guarded_digits=L,
    rows=rows,
)
(TMP / "press_nested_content.json").write_text(json.dumps(out, indent=2))
print(
    dict(
        phase=phase,
        source_bits=y0.bit_length(),
        guarded_digits=L,
        rows=[
            {
                k: v
                for k, v in row.items()
                if k not in ("B", "S", "source_charge", "full_content")
            }
            for row in rows
        ],
    ),
    flush=True,
)
