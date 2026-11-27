"""Check symbolic Gaussian spans, the terminal-bit formula and dual first tests."""

from full_span_common import (
    Q,
    Path,
    gcd,
    lcm,
    log2,
    comb,
    json,
    sys,
    reduce,
    bits_for,
    require,
    point_matrix,
    fmpz_mat,
    fmpq_mat,
    fmpq,
    ctx,
    ASSETS,
    OUTPUT,
    primitive,
    logq,
    norm,
    zero_rows,
)

OUT = OUTPUT / "structural_checks.json"


def gpoly(n, h):
    f = [1]
    for i in range(1, n + 1):
        nf = [0] * (len(f) + 1)
        for k, x in enumerate(f):
            nf[k] -= h**i * x
            nf[k + 1] += 8**i * x
        f = nf
    return f


def normalize_poly(n, p, o, s, h):
    N = (3 * n * n + n) // 2
    rr = [
        Q(
            (p[k] if k < len(p) else 0) * 8 ** (n * n) * h ** (s[k] + k * (k + 1) // 2),
            h**N * 8 ** (o[k] + k * (k + 1) // 2),
        )
        for k in range(2 * n + 1)
    ]
    require(
        all((x.denominator == 1 for x in rr)),
        "Exact obligation: all((x.denominator == 1 for x in rr))",
    )
    return [int(x) for x in rr]


rec = {"formula": [], "dual": [], "minor": []}
for h in (9, 25):
    for n in (4, 6, 8, 10, 16, 20):
        A, o, s = point_matrix(n, bits_for(n, "mask0"), h)
        f = gpoly(n, h)
        rows = []
        for j in range(n + 1):
            z = [0] * (2 * n + 1)
            for l in range(n + 1):
                div = 8 ** (l * (l + 1) // 2) * h ** ((n - l) * (n - l + 1) // 2)
                require(f[l] % div == 0, "Exact obligation: f[l] % div == 0")
                G = (-1) ** (n - l) * f[l] // div
                z[j + l] = (-1) ** (n - l) * (8 * h) ** ((l - j) ** 2 // 4) * G
                require(
                    abs(z[j + l]) <= 2**n * h ** (s[j + l] - o[j + l] - j * (n - j))
                    if s[j + l] - o[j + l] - j * (n - j) >= 0
                    else abs(z[j + l]) * h ** (j * (n - j) - (s[j + l] - o[j + l]))
                    <= 2**n,
                    "Exact obligation: abs(z[j + l]) <= 2 ** n * h ** (s[j + l] - o[j + l] - j * (n - j)) if s[j + l] - o[j + l] - j * (n - j) >= 0 else abs(z[j + l]) * h ** (j * (n - j) - (s[j + l] - o[j + l])) <= 2 ** n",
                )
            rows.append(z)
        K = fmpz_mat(rows)
        require(
            K.rank() == n + 1 and A * K.transpose() == fmpz_mat(n, n + 1),
            "Exact obligation: K.rank() == n + 1 and A * K.transpose() == fmpz_mat(n, n + 1)",
        )
        Ap, _, _ = point_matrix(n, bits_for(n, "edgeR"), h)
        N = n * (n - 1) // 2
        product = 1
        for i in range(1, n):
            product *= h**i - 8**i
        beta = h * product + (-1) ** n * (h - 8) * 8**N
        gamma = (-1) ** n * (h - 8) * h**n * 8**N
        g = gpoly(n - 1, h) + [0]
        p = [beta * f[k] + gamma * g[k] for k in range(n + 1)]
        z = normalize_poly(n, p, o, s, h)
        require(
            z[0] and Ap * fmpz_mat([z] + rows[1:]).transpose() == fmpz_mat(n, n + 1),
            "Exact obligation: z[0] and Ap * fmpz_mat([z] + rows[1:]).transpose() == fmpz_mat(n, n + 1)",
        )
        require(
            fmpz_mat([z] + rows[1:]).rank() == n + 1,
            "Exact obligation: fmpz_mat([z] + rows[1:]).rank() == n + 1",
        )
        F = max((Q(abs(x), h ** (s[k] - o[k])) for k, x in enumerate(z)))
        bound = 2**n * (h ** (N + 1) + Q(3, 2) * (h - 8) * 8**N)
        require(F <= bound, "Exact obligation: F <= bound")
        rec["formula"].append(
            dict(
                h=h,
                n=n,
                F=[F.numerator, F.denominator],
                log2F=logq(F),
                bound=[bound.numerator, bound.denominator],
                beta=beta,
                gamma=gamma,
                row=z,
            )
        )
        print(
            "formula",
            h,
            n,
            round(logq(F), 3),
            "bound",
            round(logq(bound), 3),
            flush=True,
        )
for n in (4, 6, 8):
    A, o, s = point_matrix(n, bits_for(n, "edgeR"))
    H, U = A.transpose().hnf(transform=True)
    require(
        U * A.transpose() == H and abs(U.det()) == 1, "Complete saturated point kernel"
    )
    ids = [i for i in range(H.nrows()) if not any((H[i, j] for j in range(H.ncols())))]
    K = fmpz_mat([[U[i, k] for k in range(2 * n + 1)] for i in ids])
    w = [s[k] - o[k] for k in range(2 * n + 1)]
    top = max(w)
    L0 = fmpz_mat(
        [[K[i, k] * 9 ** (top - w[k]) for k in range(2 * n + 1)] for i in range(n + 1)]
    )
    L, LT = L0.lll(transform=True)
    require(LT * L0 == L and abs(LT.det()) == 1, "Full weighted lattice preserved")
    Lq = fmpq_mat(L)
    Ginv = (Lq * Lq.transpose()).inv()
    dual = 9**top * Ginv * Lq
    den = lcm(
        *(int(dual[i, k].denominator) for i in range(n + 1) for k in range(2 * n + 1))
    )
    B0 = fmpz_mat(
        [[int(dual[i, k] * den) for k in range(2 * n + 1)] for i in range(n + 1)]
    )
    B, T = B0.lll(transform=True)
    require(
        abs(T.det()) == 1 and T * B0 == B,
        "Exact obligation: abs(T.det()) == 1 and T * B0 == B",
    )
    candidates = [
        Q(sum((int(B[i, k]) ** 2 for k in range(2 * n + 1))), den**2)
        for i in range(n + 1)
    ]
    best = min(candidates)
    best_i = candidates.index(best)
    witness = [Q(int(B[best_i, k]), den) for k in range(2 * n + 1)]
    pairings = [
        sum((witness[k] * Q(int(K[i, k]), 9 ** w[k]) for k in range(2 * n + 1)))
        for i in range(n + 1)
    ]
    require(
        all((x.denominator == 1 for x in pairings)),
        "Exact obligation: all((x.denominator == 1 for x in pairings))",
    )
    Proj = Lq.transpose() * Ginv * Lq
    edge = [
        [
            Q(int(Proj[k, c].numerator), int(Proj[k, c].denominator))
            for k in range(2 * n + 1)
        ]
        for c in (0, 2 * n)
    ]
    dot = lambda a, b: sum((x * y for x, y in zip(a, b)))
    a, b = edge
    while True:
        if dot(a, a) > dot(b, b):
            a, b = (b, a)
        if not dot(a, a):
            a = b
            break
        x = dot(a, b) / dot(a, a)
        m = (2 * x.numerator + x.denominator) // (2 * x.denominator)
        if not m:
            break
        b = [y - m * x for x, y in zip(a, b)]
    edge_min = dot(a, a)
    require(
        dot(a, a) <= dot(b, b) and 2 * abs(dot(a, b)) <= dot(a, a),
        "Exact obligation: dot(a, a) <= dot(b, b) and 2 * abs(dot(a, b)) <= dot(a, a)",
    )
    require(
        dot(a, a) * dot(b, b) > dot(a, b) ** 2,
        "Exact obligation: dot(a, a) * dot(b, b) > dot(a, b) ** 2",
    )
    require(best > 0 and edge_min > 0, "Exact obligation: best > 0 and edge_min > 0")
    rec["dual"].append(
        dict(
            n=n,
            candidate_norm_squared=[best.numerator, best.denominator],
            edge_min_squared=[edge_min.numerator, edge_min.denominator],
            candidate_strictly_smaller=best < edge_min,
            candidate=[[x.numerator, x.denominator] for x in witness],
            kernel_pairings=[int(x) for x in pairings],
            reduced_edge_gram=[
                [x.numerator, x.denominator] for x in (dot(a, a), dot(a, b), dot(b, b))
            ],
        )
    )
    print(
        "dual",
        n,
        "candidate log2norm",
        round(logq(best) / 2, 3),
        "edge log2norm",
        round(logq(edge_min) / 2, 3),
        "strict",
        best < edge_min,
        flush=True,
    )
for n in (10, 12):
    for name in ("mask0", "edgeR", "struct"):
        A, _, _ = point_matrix(n, bits_for(n, name))
        H = A.transpose().hnf()
        ids = [i for i in range(H.nrows()) if any((H[i, k] for k in range(n)))]
        I = abs(int(fmpz_mat([[H[i, k] for k in range(n)] for i in ids]).det()))
        gram = int((A * A.transpose()).det())
        sq = Q(gram, comb(2 * n + 1, n) * I * I)
        rec["minor"].append(
            dict(
                n=n,
                word=name,
                squared_ratio_lower=[sq.numerator, sq.denominator],
                log2_ratio_lower=logq(sq) / 2,
            )
        )
        print("minor-lower", n, name, round(logq(sq) / 2, 3), flush=True)
OUT.write_text(json.dumps(rec, indent=2) + "\n")
print(
    "PASS: Gaussian/terminal-bit formulas in both bases and exact dual candidates",
    flush=True,
)
