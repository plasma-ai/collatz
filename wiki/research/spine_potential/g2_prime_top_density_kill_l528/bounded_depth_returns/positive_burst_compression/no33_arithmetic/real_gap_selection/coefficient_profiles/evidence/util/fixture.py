"""Reprice unchanged rows from the complete selected center module."""

import math
from flint import fmpz_poly as P, fmpz_mat
from core import require, load, phi_bits, poly_kernel_ok, full_pair, degree
from periodic import original_columns, prefix_data


def vp(x, p):
    require(x, "x")
    v = 0
    x = abs(int(x))
    while x % p == 0:
        x //= p
        v += 1
    return v


def run(name, key, bits, base=3):
    a = load(name)
    n = a["n"]
    M = 8 * n
    d = 2 * n
    c = prefix_data(bits)
    ph = phi_bits(n, bits)
    rows = [[P(f) for f in R] for R in a[key]]
    require(
        all((poly_kernel_ok(n, ph, R) for R in rows)),
        "all((poly_kernel_ok(n, ph, R) for R in rows))",
    )
    vals = [
        [
            sum(
                (
                    int(f[j]) * 8**j * base ** (2 * (degree(R) - j))
                    for j in range(f.degree() + 1)
                )
            )
            for f in R
        ]
        for R in rows
    ]
    require(fmpz_mat(vals).rank() == n + 1, "fmpz_mat(vals).rank() == n + 1")
    E, V, Ac, Bc = original_columns(n, M, d, bits, base)
    rec = []
    newpairs = []
    for R, rv in zip(rows, vals):
        A = sum((rv[k] * Ac[k] for k in range(d + 1)))
        B = sum((rv[k] * Bc[k] for k in range(d + 1)))
        if base == 3:
            require(
                [A, B] == list(full_pair(n, rv, bits)),
                "[A, B] == list(full_pair(n, rv, bits))",
            )
        Er = max(
            (
                (2 * M + 5) * k
                + (M - k) * (M - k - 1)
                + 2 * c[M - k]
                + 5 * (M - k)
                - vp(rv[k], base)
                for k in range(d + 1)
                if rv[k]
            )
        )
        delta = E - Er
        require(
            delta >= 0 and A % base**delta == B % base**delta == 0,
            "delta >= 0 and A % base ** delta == B % base ** delta == 0",
        )
        Ap, Bp = (A // base**delta, B // base**delta)
        ell = M + n + 1
        W = min(
            (
                vp(rv[k], 2)
                + 3 * M * k
                + 3 * ((ell - k) * (ell - k - 1) // 2 + c[ell - k])
                + 7 * ell
                for k in range(d + 1)
                if rv[k]
            )
        )
        H = max(abs(Ap), abs(Bp))
        require(H, "H")
        g = math.gcd(abs(Ap), abs(Bp))
        vg = vp(g, 2)
        raw = V - (5 * max(map(abs, rv)) * base**E).bit_length()
        rec.append(
            dict(
                D=degree(R),
                old_strict_surplus=raw,
                Er=Er,
                removed_native_exponent=delta,
                coordinate_precision=W,
                profile_strict_surplus=W - H.bit_length(),
                full_gcd_strict_surplus=W - vg - (H // g).bit_length(),
                extra_odd_gcd_bits=(g >> vg).bit_length(),
            )
        )
        newpairs.append([Ap, Bp])
    require(fmpz_mat(newpairs).rank() == 2, "fmpz_mat(newpairs).rank() == 2")
    return dict(
        asset=name,
        rows_key=key,
        n=n,
        base=base,
        point_rank=n + 1,
        original_pair_rank=2,
        min_old=min((x["old_strict_surplus"] for x in rec)),
        min_profile=min((x["profile_strict_surplus"] for x in rec)),
        min_full_gcd=min((x["full_gcd_strict_surplus"] for x in rec)),
        rows=rec,
    )
