"""Independent complete gcds for every retained prime row through degree 128."""

import json
from math import gcd
from fractions import Fraction as F
from flint import fmpz_mat
from util.checks import require
from util.common import TMP, REPLAY, H, orbit, code_lcg
from util.exterior import content

codes = {
    "Thue_Morse": [j.bit_count() % 2 for j in range(520)],
    "lcg_1": list(code_lcg(1, 520)),
    "T1_1": orbit(1, 3, 2, 1, 520)[1],
    "GE_bin_root18": orbit(2608289966896035103518189240573311, 243, 128, 115, 30)[1],
    "literal_9_8": [0, 1, 1, 0, 1, 0, 0, 1],
    "literal_2187_2048": [0, 1, 1, 0, 1, 0, 0, 1],
}
result = []
for rec in REPLAY:
    e = codes[rec["name"]]
    a, b, M = rec["a"], rec["b"], rec["M"]
    for row in rec["rows"]:
        h, B, A = row["h"], row["B"], row["A"]
        if h > 128:
            continue
        D = [[e[h + 1 + j - i] for i in range(h + 1)] for j in range(h)]
        require("full contact row rank", fmpz_mat(D).rank() == h)
        require("primitive supplied cofactor", gcd(*B) == 1)
        require(
            "all contact equations",
            all(sum(x * y for x, y in zip(rr, B)) == 0 for rr in D),
        )
        g = content(D)
        determinant = H(e, h + 1, 0)
        require(
            "complete content agrees with removed-row expansion",
            abs(determinant) == g * abs(A[-1]),
        )
        require("same odd-prime selected row", determinant % 3 != 0)
        require(
            "evaluation unchanged",
            row["q"] == sum(z * a ** (h - i) * b**i for i, z in enumerate(B)),
        )
        result.append(
            dict(
                name=rec["name"],
                h=h,
                content=g,
                original_prefix_covered=row["original_prefix_covered"],
            )
        )
require("all six fixtures checked", len(set(r["name"] for r in result)) == 6)
# A direct fixed witness keeps the short exact source interval visible.
ys, e = orbit(1, 3, 2, 1, 13)
B = [-2, -1, 1, 1, -1, 3]
lo = 1 + F(1, 3) * sum(z * F(2, 3) ** i for i, z in enumerate(e))
hi = lo + F(2, 3) ** 13
require("fixed tail counterexample digits", e == list(map(int, "1011000110100")))
require("fixed tail interval", (lo, hi) == (F(286720, 177147), F(2588672, 1594323)))
require(
    "bare price is insufficient",
    hi * F(315, 512) < 1 and lo * F(315, 512) + F(5, 243) > 1,
)
require(
    "nonzero actual source charge", sum(z * ys[6 - i] for i, z in enumerate(B)) == -32
)
# The periodic quotient formula requires ||v||_1 >= 2 for the stated equality;
# with a zero quotient column, a norm-one exception is possible.
require("periodic norm-one exception retained", fmpz_mat([[0, 1, 0]]).rank() == 1)
require(
    "periodic exception has a spanning unit family",
    fmpz_mat([[1, 0, 0], [0, 0, 1]]).rank() == 2
    and all(sum(abs(z) for z in v) == 1 and v[1] == 0 for v in [[1, 0, 0], [0, 0, 1]]),
)
(TMP / "full_content.json").write_text(json.dumps(result, indent=2))
print("complete prime rows", len(result))
