"""Binary trace prefixes: large complete cofactor content at 3-unit normal orders."""

from util.checks import require
import json
import math
from math import gcd
from flint import fmpz_mat
from util.common import TMP, orbit


def mul(x, y, m, poly):
    z = 0
    while y:
        if y & 1:
            z ^= x
        y >>= 1
        x <<= 1
        if x & 1 << m:
            x ^= poly
    return z


def case(m, poly):
    P = (1 << m) - 1
    elements = []
    x = 1
    for _ in range(P):
        elements.append(x)
        x = mul(x, 2, m, poly)
    require(
        "trace_family:28: x == 1 and sorted(elements) == list(range(1, P + 1))",
        x == 1 and sorted(elements) == list(range(1, P + 1)),
    )
    word = []
    for u in elements:
        z, t = (0, u)
        for _ in range(m):
            z ^= t
            t = mul(t, t, m, poly)
        require("trace_family:35: z in (0, 1)", z in (0, 1))
        word.append(z)
    k, s = (1 << m - 1, 1 << m - 2)
    require("trace_family:38: sum(word) == k", sum(word) == k)
    require(
        "trace_family:39: all((sum((word[j] * word[(j + i) % P] for j in range(P))) == s for i in range(1, P)))",
        all(
            (
                sum((word[j] * word[(j + i) % P] for j in range(P))) == s
                for i in range(1, P)
            )
        ),
    )
    H = fmpz_mat([[word[(i + j) % P] for j in range(P)] for i in range(P)])
    D = int(H.det())
    expected_exp = m - 1 + (m - 2) * (P - 1) // 2
    require(
        "trace_family:43: abs(D) == 1 << expected_exp and D % 3",
        abs(D) == 1 << expected_exp and D % 3,
    )
    h = P - 1
    A = fmpz_mat([[word[(h + 1 + r - i) % P] for i in range(P)] for r in range(h)])
    null, dim = A.nullspace()
    require("trace_family:47: dim == 1", dim == 1)
    B = [int(null[i, 0]) for i in range(P)]
    g0 = gcd(*B)
    B = [z // g0 for z in B]
    require(
        "trace_family:51: all((abs(z) == 1 for z in B))", all((abs(z) == 1 for z in B))
    )
    Ah = sum((B[i] * word[(h - i) % P] for i in range(P)))
    require("trace_family:53: abs(Ah) == k and Ah % 3", abs(Ah) == k and Ah % 3)
    g = abs(D // Ah)
    require(
        "trace_family:55: g == 1 << (m - 2) * (P - 1) // 2",
        g == 1 << (m - 2) * (P - 1) // 2,
    )
    for t in range(h + 1, 2 * h + 1):
        require(
            "trace_family:57: sum((B[i] * word[(t - i) % P] for i in range(P))) == 0",
            sum((B[i] * word[(t - i) % P] for i in range(P))) == 0,
        )
    require(
        "trace_family:58: sum((B[i] * word[(2 * h + 1 - i) % P] for i in range(P))) != 0",
        sum((B[i] * word[(2 * h + 1 - i) % P] for i in range(P))) != 0,
    )
    a, b, M = (243, 128, 115)
    L = 2 * h + 2
    e = [word[j % P] for j in range(L)]
    modulus = b**L
    forcing = sum((d * a ** (L - 1 - j) * b**j for j, d in enumerate(e)))
    residue = -M * forcing * pow(a, -L, modulus) % modulus
    y0 = residue + modulus * ((106 - residue) * pow(modulus, -1, 115) % 115)
    if y0 == 0:
        y0 += 115 * modulus
    ys, actual = orbit(y0, a, b, M, L)
    require(
        "trace_family:72: actual == e and len(actual) == L",
        actual == e and len(actual) == L,
    )
    u0 = (36 * y0 - 136) // 115 - 1
    require(
        "trace_family:74: 115 * (u0 + 1) == 36 * y0 - 136 and u0 > 0",
        115 * (u0 + 1) == 36 * y0 - 136 and u0 > 0,
    )
    u = u0
    for j, d in enumerate(e):
        for bit in map(int, "1101110" if d else "1110110"):
            require("trace_family:78: u % 2 == bit", u % 2 == bit)
            u = (3 * u + 1) // 2 if bit else u // 2
        require(
            "trace_family:80: 115 * (u + 1) == 36 * ys[j + 1] - 136",
            115 * (u + 1) == 36 * ys[j + 1] - 136,
        )
    Acoef = [sum((B[i] * e[j - i] for i in range(j + 1))) for j in range(h + 1)]
    p = sum((z * b**i * a ** (h - i) for i, z in enumerate(Acoef)))
    q = sum((z * b**i * a ** (h - i) for i, z in enumerate(B)))
    J = M * p + a * y0 * q
    require(
        "trace_family:85: J and J % 3 and (J % b ** (2 * h + 1) == 0)",
        J and J % 3 and (J % b ** (2 * h + 1) == 0),
    )
    return dict(
        m=m,
        field_polynomial=poly,
        period=P,
        h=h,
        ell=2 * h + 1,
        word=word,
        B=B,
        determinant=D,
        complete_content=g,
        content_bits=g.bit_length() - 1,
        primitive_norm=sum(map(abs, B)),
        A_h=Ah,
        finite_GE_y0=y0,
        finite_literal_u0=u0,
        finite_GE_source_bits=y0.bit_length(),
        finite_GE_allowed_digits=L,
        finite_GE_value=J,
        finite_GE_value_to_modulus_bits=math.log2(abs(J)) - (2 * h + 1) * 7,
    )


out = [case(m, p) for m, p in [(3, 11), (4, 19), (5, 37), (6, 67), (7, 131)]]
(TMP / "trace_content.json").write_text(json.dumps(out, indent=2))
for rec in out:
    print(
        {
            k: v
            for k, v in rec.items()
            if k
            not in (
                "word",
                "B",
                "determinant",
                "complete_content",
                "finite_GE_y0",
                "finite_literal_u0",
                "finite_GE_value",
            )
        },
        flush=True,
    )
