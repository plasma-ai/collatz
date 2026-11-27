"""Three exact Gaussian rows on a constant block, with full native prices."""

from __future__ import annotations

from core import degree, mono, phi_bits, poly_kernel_ok, require
from edges import gauss
from flint import ctx, fmpz_mat, fmpz_poly as Poly
from periodic import original_columns, prefix_data
from profile_body import valuation

ctx.threads = 1


def fixed_bits(length, bit):
    out = [j.bit_count() % 2 for j in range(length)]
    n = 4
    while 7 * n - 1 < length:
        for j in range(7 * n - 1, min(9 * n, length - 1) + 1):
            if j <= 9 * n - 1:
                out[j] = bit
        n *= 2
    return out


def family(n, a, bit, count=2):
    G = gauss(n)
    out = []
    for j in range(a, a + count):
        cut = 0 if j == 0 else j - 1
        R = [Poly([]) for _ in range(2 * n + 1)]
        for m in range(n + 1):
            e = n * n - j * m + bit * (m - cut)
            require(e >= 0, 'Exact check: e >= 0')
            R[j + m] = (-1) ** m * mono(e) * G[m]
        out.append(R)
    return out


def check(n, a, bit, fixed=False, count=2):
    bits = (
        fixed_bits(9 * n + 2, bit)
        if fixed
        else [j.bit_count() % 2 for j in range(9 * n + 2)]
    )
    lo = 8 * n - a - n - count + 2
    hi = 8 * n + n - a - 1
    if not fixed:
        bits[lo : hi + 1] = [bit] * (hi - lo + 1)
    require(
        bits[lo : hi + 1] == [bit] * (2 * n + count - 2),
        'Exact check: bits[lo:hi + 1] == [bit] * (2 * n + count - 2)',
    )
    ph = phi_bits(n, bits)
    rows = family(n, a, bit, count)
    t = bit
    for R in rows:
        require(poly_kernel_ok(n, ph, R), 'Exact check: poly_kernel_ok(n, ph, R)')
        for k, p in enumerate(R):
            o = (4 * n * n - k * k + 3) // 4
            s = (4 * n * n + 4 * n * k - 3 * k * k) // 4 + t
            require(
                all(p[e] == 0 for e in range(o)) and p.degree() <= s,
                'Exact check: all((p[e] == 0 for e in range(o))) and p.degree() <= s',
            )
    H = max(sum(abs(int(c)) for c in p.coeffs()) for R in rows for p in R)
    require(2**n >= H, 'Exact check: H <= 2 ** n')
    out = dict(
        n=n, a=a, bit=bit, rows=count, fixed_word=fixed, slack=t, l1=H, prices=[]
    )
    c = prefix_data(bits)
    for base in [3, 5]:
        E, V, Ac, Bc = original_columns(n, 8 * n, 2 * n, bits, base=base)
        values = []
        pairs = []
        marg = []
        drops = []
        for R in rows:
            D = degree(R)
            weights = [8**j * base ** (2 * (D - j)) for j in range(D + 1)]
            rv = [
                sum((int(x) * weights[j] for j, x in enumerate(p.coeffs()))) for p in R
            ]
            A = sum(rv[k] * Ac[k] for k in range(2 * n + 1))
            B = sum(rv[k] * Bc[k] for k in range(2 * n + 1))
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
            fac = base**drop
            require(A % fac == B % fac == 0, 'Exact check: A % fac == B % fac == 0')
            A //= fac
            B //= fac
            ell = 9 * n + 1
            W = min(
                valuation(rv[k], 2)
                + 24 * n * k
                + 3 * ((ell - k) * (ell - k - 1) // 2 + c[ell - k])
                + 7 * ell
                for k in range(2 * n + 1)
                if rv[k]
            )
            require(
                V + 3 * n * (n - 1) // 2 <= W,
                'Exact check: W >= V + 3 * n * (n - 1) // 2',
            )
            require(A or B, 'Exact check: A or B')
            values.append(rv)
            pairs.append([A, B])
            marg.append(W - max(abs(A), abs(B)).bit_length())
            drops.append(drop)
        require(
            fmpz_mat(values).rank() == count and fmpz_mat(pairs).rank() == 2,
            'Exact check: fmpz_mat(values).rank() == count and fmpz_mat(pairs).rank() == 2',
        )
        out['prices'].append(
            dict(
                base=base,
                point_rank=count,
                pair_rank=2,
                min_strict=min(marg),
                max_strict=max(marg),
                removed=[min(drops), max(drops)],
            )
        )
        if base == 3:
            require(min(marg) > 0, 'Exact check: min(marg) > 0')
        else:
            require(max(marg) < 0, 'Exact check: max(marg) < 0')
    return out
