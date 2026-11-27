"""Small-integer balanced-pair determinant with its exact rational scale."""
from fractions import Fraction as F
from math import gcd
import json
from pathlib import Path
from flint import fmpz_mat
from .native import source, v2
from .filters import qdet, make_fields, assignment, FILTERS

def coefficients(word, r, shift=0):
    # epsilon_m=1 for pair 23, zero for pair 32.
    eps = [int(word[2 * j][0] == 2) for j in range(len(word) // 2)]
    delta = [x - y for x, y in zip(eps, eps[1:])]
    z = [128 * delta[i + 1] - 243 * delta[i] for i in range(len(delta) - 1)]
    n = r - 1
    mat = [[z[shift + i + j] for j in range(n)] for i in range(n)]
    H = int(fmpz_mat(mat).det()) if n else 1
    dd = delta[shift:shift + n]
    bordered = [rr + [dd[i]] for i, rr in enumerate(mat)] + [dd + [0]]
    J = -int(fmpz_mat(bordered).det())
    if shift:
        raise NotImplementedError("unshifted formula only")
    k0 = word[0][0]
    h = k0 - 2
    d0 = 34 + 9 * eps[0]
    aa = -115 * (1 << h) * H
    bb = -(d0 * H + 1152 * J)
    scale2, scale3 = 7 * n * n - h * (n + 1), 5 * n * n + 3 * n
    return aa, bb, scale2, scale3

def check():
    bits = json.loads((Path(__file__).parents[1] / "assets/balanced_word.json").read_text())["pairs"]
    if len(bits) != 3016 or set(bits) - {"0", "1"}:
        raise ArithmeticError("balanced fixture domain")
    word = [(k, 1) for bit in bits for k in ((2, 3) if bit == "1" else (3, 2))]
    native_value = source(word)
    fields = make_fields(word, FILTERS["pair"])
    for r in (2, 3, 6, 12, 40, 320, 1500):
        aa, bb, s2, s3 = coefficients(word, r)
        g = gcd(aa, bb)
        if not g:
            raise ArithmeticError("retained balanced determinant vanished")
        cert = assignment(fields[3], r, 2) - s2 - v2(g)
        ap, bp = aa // g, bb // g
        height = abs(ap) + abs(bp)
        value = ap * native_value + bp
        if value and v2(value) < cert:
            raise ArithmeticError("balanced native valuation")
        if value and cert >= 0 and (1 << cert) > height * native_value:
            raise ArithmeticError("balanced original price")
        if r <= 12:
            scale = F(2) ** s2 / 3 ** s3
            offsets = fields[2][::2]
            for x in (F(0), F(1), F(17, 11)):
                direct = qdet([[-115*x + offsets[i+j] for j in range(r)] for i in range(r)])
                if direct != scale * (aa*x+bb):
                    raise ArithmeticError("balanced full rational factorization")
        if r == 1500 and not (cert == 20992 and height.bit_length() == 17466 and ap*bp > 0 and (height << 3526) < (1 << cert)):
            raise ArithmeticError("retained large balanced signed row")
    return 7
