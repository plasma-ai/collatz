"""Literal allowed coefficient positions and their saturated integer kernel."""

from flint import fmpz_mat, fmpz_poly as P, nmod_mat
from core import require, phi_bits, poly_kernel_ok, evaluate, words, degree
from sparse import reduce_sparse
from periodic import original_columns, prefix_data


def valuation(v, p):
    require(v, "v")
    v = abs(int(v))
    r = 0
    while v % p == 0:
        v //= p
        r += 1
    return r


def body(n, bits, delta):
    ph = phi_bits(n, bits)
    bounds = []
    coords = []
    for k in range(2 * n + 1):
        lo = max(0, (4 * n * n - k * k + 3) // 4)
        hi = (4 * n * n + 4 * n * k - 3 * k * k) // 4 + delta
        bounds.append((lo, hi))
        coords.extend(((k, j) for j in range(lo, hi + 1)))
    equations = []
    for i in range(1, n + 1):
        eq = {}
        for v, (k, j) in enumerate(coords):
            eq.setdefault(ph[i - k] + j, {})[v] = 1
        equations.extend(eq.values())
    ar, roots, mapping, dead, pos = reduce_sparse(equations, len(coords))
    if ar:
        B = fmpz_mat(ar)
        L, U = B.transpose().lll(transform=True)
        require(
            U * B.transpose() == L and abs(int(U.det())) == 1,
            "U * B.transpose() == L and abs(int(U.det())) == 1",
        )
        ker = [
            [int(U[i, j]) for j in range(U.ncols())]
            for i in range(L.nrows())
            if not any((L[i, j] for j in range(L.ncols())))
        ]
        require(
            len(ker) == len(roots) - nmod_mat(ar, 2**61 - 1).rank(),
            "len(ker) == len(roots) - nmod_mat(ar, 2 ** 61 - 1).rank()",
        )
    else:
        ker = [[int(i == j) for j in range(len(roots))] for i in range(len(roots))]
    lifted = [
        [0 if dead[root] else sg * v[pos[root]] for root, sg in mapping] for v in ker
    ]
    for v in lifted:
        require(
            all((sum((c * v[j] for j, c in e.items())) == 0 for e in equations)),
            "all((sum((c * v[j] for j, c in e.items())) == 0 for e in equations))",
        )
    if not lifted:
        return (
            [],
            dict(dim=0, variables=len(coords), equations=len(equations), bounds=bounds),
        )
    LL = fmpz_mat(lifted).lll()
    rows = []
    for i in range(LL.nrows()):
        polys = [[0] * (hi + 1) for lo, hi in bounds]
        for v, (k, j) in enumerate(coords):
            polys[k][j] = int(LL[i, v])
        rows.append([P(x) for x in polys])
    require(
        all((poly_kernel_ok(n, ph, R) for R in rows)),
        "all((poly_kernel_ok(n, ph, R) for R in rows))",
    )
    return (
        rows,
        dict(
            dim=len(rows),
            variables=len(coords),
            equations=len(equations),
            bounds=bounds,
        ),
    )


def report(n, name):
    bits = (
        [int(j % 10 == 9) for j in range(9 * n + 2)]
        if name == "p10"
        else words(n, name)
    )
    ph = phi_bits(n, bits)
    screens = []
    for delta in sorted(
        {0, (n * n + 7) // 8, (n * n + 3) // 4, (n * n + 1) // 2, n * n}
    ):
        rows, meta = body(n, bits, delta)
        vals = []
        chosen = []
        for R in sorted(
            rows, key=lambda R: max((sum((abs(int(c)) for c in p.coeffs())) for p in R))
        ):
            v = evaluate(R)
            if fmpz_mat(vals + [v]).rank() > len(vals):
                chosen.append(R)
                vals.append(v)
            if len(vals) == n + 1:
                break
        meta.update(delta=delta, point_rank=len(vals))
        screens.append(meta)
        if len(vals) < n + 1:
            continue
        M = 8 * n
        d = 2 * n
        c = prefix_data(bits)
        E, V, Ac, Bc = original_columns(n, M, d, bits)
        out = []
        pairs = []
        uniformV = V + 3 * n * (n - 1) // 2
        for R, rv in zip(chosen, vals):
            D = degree(R)
            h = max((sum((abs(int(x)) for x in p.coeffs())) for p in R))
            A = sum((rv[k] * Ac[k] for k in range(d + 1)))
            B = sum((rv[k] * Bc[k] for k in range(d + 1)))
            Er = max(
                (
                    (2 * M + 5) * k
                    + (M - k) * (M - k - 1)
                    + 2 * c[M - k]
                    + 5 * (M - k)
                    - valuation(rv[k], 3)
                    for k in range(d + 1)
                    if rv[k]
                )
            )
            require(Er <= E - 2 * D + 2 * delta, "Er <= E - 2 * D + 2 * delta")
            removed = E - Er
            if removed >= 0:
                factor = 3**removed
                require(A % factor == B % factor == 0, "A % factor == B % factor == 0")
                A //= factor
                B //= factor
            else:
                A *= 3 ** (-removed)
                B *= 3 ** (-removed)
            H = max(abs(A), abs(B))
            require(H, "H")
            ell = M + n + 1
            W = min(
                (
                    valuation(rv[k], 2)
                    + 3 * M * k
                    + 3 * ((ell - k) * (ell - k - 1) // 2 + c[ell - k])
                    + 7 * ell
                    for k in range(d + 1)
                    if rv[k]
                )
            )
            require(W >= uniformV, "W >= uniformV")
            Hb = 5 * h * 8 ** (n * n) * 3 ** (E + 2 * delta - 2 * n * n)
            require(H <= Hb, "H <= Hb")
            out.append(
                dict(
                    D=D,
                    l1_height=h,
                    Er=Er,
                    precision=W,
                    strict_surplus=W - H.bit_length(),
                    uniform_strict_surplus=uniformV - Hb.bit_length(),
                )
            )
            pairs.append([A, B])
        require(fmpz_mat(pairs).rank() == 2, "fmpz_mat(pairs).rank() == 2")
        return dict(
            n=n,
            name=name,
            prefix=bits,
            screens=screens,
            rows=out,
            min_strict_surplus=min((x["strict_surplus"] for x in out)),
            min_uniform_strict_surplus=min((x["uniform_strict_surplus"] for x in out)),
            polynomials=[[[int(c) for c in p.coeffs()] for p in R] for R in chosen],
        )
    return dict(n=n, name=name, prefix=bits, screens=screens, unresolved=True)
