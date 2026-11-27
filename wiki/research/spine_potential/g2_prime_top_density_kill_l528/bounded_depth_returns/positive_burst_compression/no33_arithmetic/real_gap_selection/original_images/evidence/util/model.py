"""Complete original evaluation and literal profile costs; exact guards."""

from __future__ import annotations

import math
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
ASSETS = Path(__file__).resolve().parent.parent / "assets"
sys.path.insert(0, str(BASE / "coefficient_profiles/evidence/util"))
sys.path.insert(0, str(BASE / "joint_boundaries/evidence/util"))

from flint import ctx, fmpz_poly as P  # noqa: E402
from flint import fmpz_mat as fmpz_mat  # noqa: E402

from core import degree, require  # noqa: E402
from core import phi_bits as phi_bits, poly_kernel_ok as poly_kernel_ok  # noqa: E402
from periodic import original_columns, prefix_data  # noqa: E402
from profile_body import valuation  # noqa: E402

ctx.threads = 1
LOG3 = math.log2(3)


def word_bits(n):
    bits = [0] * (9 * n + 2)
    bits[6 * n + 1 : 9 * n] = [0] * (n - 2) + [1] * (2 * n - 1) + [0, 1]
    return bits


def credit(n, t):
    c0 = 118.5 - 66 * LOG3
    c1 = 73.5 - 46 * LOG3
    return c0 * n * n + c1 * n + 7 - math.log2(5) - 2 * t * LOG3


def l1(R):
    return max(sum(abs(int(a)) for a in p.coeffs()) for p in R if p != 0)


def window_ok(n, t, R):
    for k, p in enumerate(R):
        lo = (4 * n * n - k * k + 3) // 4
        hi = (4 * n * n + 4 * n * k - 3 * k * k) // 4 + t
        if p != 0 and (any(p[j] != 0 for j in range(lo)) or p.degree() > hi):
            return False
    return True


class Pricer:
    def __init__(self, n, t, bits):
        self.n, self.t, self.bits = n, t, bits
        self.c = prefix_data(bits)
        self.cols = {b: original_columns(n, 8 * n, 2 * n, bits, base=b) for b in (3, 5)}

    def rv(self, R, base, D):
        return [
            sum(int(p[j]) * 8**j * base ** (2 * (D - j)) for j in range(p.degree() + 1))
            if p != 0
            else 0
            for p in R
        ]

    def profile_pair(self, R):
        """Linear map R -> 3^(E+2t)(P,Q)(R(q)); integral on L_t (L9981)."""
        n, t = self.n, self.t
        D = max(degree(R), t)
        E, V, Ac, Bc = self.cols[3]
        rv = self.rv(R, 3, D)
        A = sum(rv[k] * Ac[k] for k in range(2 * n + 1))
        Bv = sum(rv[k] * Bc[k] for k in range(2 * n + 1))
        fac = 3 ** (2 * D - 2 * t)
        require(A % fac == 0 and Bv % fac == 0, "L9981 integrality")
        return A // fac, Bv // fac

    def native(self, R, base):
        """Native exact division as in joint_boundaries prices.py; strict surplus."""
        n, c = self.n, self.c
        D = degree(R)
        E, V, Ac, Bc = self.cols[base]
        rv = self.rv(R, base, D)
        A = sum(rv[k] * Ac[k] for k in range(2 * n + 1))
        Bv = sum(rv[k] * Bc[k] for k in range(2 * n + 1))
        Er = max(
            (16 * n + 5) * k
            + (8 * n - k) * (8 * n - k - 1)
            + 2 * c[8 * n - k]
            + 5 * (8 * n - k)
            - valuation(rv[k], base)
            for k in range(2 * n + 1)
            if rv[k]
        )
        drop = E - Er
        require(drop >= 0, "native drop")
        fac = base**drop
        require(A % fac == 0 and Bv % fac == 0, "native division")
        A //= fac
        Bv //= fac
        ell = 9 * n + 1
        W = min(
            valuation(rv[k], 2)
            + 24 * n * k
            + 3 * ((ell - k) * (ell - k - 1) // 2 + c[ell - k])
            + 7 * ell
            for k in range(2 * n + 1)
            if rv[k]
        )
        require(V + 3 * n * (n - 1) // 2 <= W, "precision")
        return A, Bv, W - max(abs(A), abs(Bv)).bit_length(), drop


def paid(n, t, height):
    """Exact comparison Credit(n,t)>log2(height), with no rounded logs."""
    E, V = 68 * n * n + 46 * n, 120 * n * n + 75 * n + 7
    W = V + 3 * n * (n - 1) // 2
    return 2**W > 5 * height * 3 ** (E + 2 * t - 2 * n * n) * 8 ** (n * n)


def v2(value):
    value = abs(int(value))
    require(value != 0, "finite valuation input")
    return (value & -value).bit_length() - 1


def dim_upper(n, ph, t):
    """Modular nullity is an upper bound, matched by explicit rows when used."""
    from coefficients import system
    from flint import nmod_mat

    coords, equations = system(n, ph, t)
    matrix = nmod_mat(len(equations), len(coords), 2**61 - 1)
    for i, row in enumerate(equations.values()):
        while row:
            bit = row & -row
            matrix[i, bit.bit_length() - 1] = 1
            row -= bit
    return len(coords) - matrix.rank()


def read_row(name):
    import json

    data = json.loads((ASSETS / name).read_text())
    require(len(data["prefix"]) == 9 * data["n"] + 2, "complete retained prefix length")
    require(all(bit in (0, 1) for bit in data["prefix"]), "binary prefix")
    return data, decode(data["row"], data["n"])


def decode(sparse, n):
    require(len(sparse) == 2 * n + 1, "complete coordinate list")
    result = []
    for coordinate in sparse:
        p = P([])
        seen = set()
        for exponent, coefficient in coordinate:
            require(
                isinstance(exponent, int) and exponent >= 0 and exponent not in seen,
                "unique nonnegative exponents",
            )
            require(
                isinstance(coefficient, int) and coefficient != 0,
                "nonzero integer coefficients",
            )
            seen.add(exponent)
            p[exponent] = coefficient
        result.append(p)
    return result
