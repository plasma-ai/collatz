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

OUT = OUTPUT / "attack_checks.json"
"Exact finite spans, perturbation ranks and minor bounds."
result = {"zero": [], "edge": [], "perturbation": [], "minor": []}
for n in (4, 6, 8, 10, 16, 20):
    rows, o, s = zero_rows(n)
    maxf = max((norm(r, o, s) for r in rows))
    rec = dict(
        n=n,
        rank=n + 1,
        F=[maxf.numerator, maxf.denominator],
        log2F=logq(maxf),
        rows=rows,
    )
    result["zero"].append(rec)
    print("zero", n, round(logq(maxf), 3), flush=True)
    A, _, _ = point_matrix(n, bits_for(n, "edgeR"))
    cir = [
        (-1) ** j
        * int(
            fmpz_mat(
                [[A[i, k] for k in range(n + 1) if k != j] for i in range(n)]
            ).det()
        )
        for j in range(n + 1)
    ]
    g = abs(reduce(gcd, cir))
    require(g, "Exact obligation: g")
    cir = [x // g for x in cir] + [0] * n
    K = fmpz_mat([cir] + rows[1:])
    require(
        cir[0] and K.rank() == n + 1 and (A * K.transpose() == fmpz_mat(n, n + 1)),
        "Exact obligation: cir[0] and K.rank() == n + 1 and (A * K.transpose() == fmpz_mat(n, n + 1))",
    )
    nf = max(
        (norm([int(K[i, k]) for k in range(2 * n + 1)], o, s) for i in range(n + 1))
    )
    result["edge"].append(
        dict(
            n=n,
            rank=n + 1,
            F=[nf.numerator, nf.denominator],
            log2F=logq(nf),
            circuit=cir,
        )
    )
    print("edge", n, round(logq(nf), 3), flush=True)
for n in (4, 6, 8):
    rows, o, s = zero_rows(n)
    q = fmpq(8, 9)
    for p in (0, 1, n - 1):
        M0 = fmpq_mat(
            [
                [
                    q ** ((i - k) * (i - k - 1) // 2) * fmpq(8 ** o[k], 9 ** s[k])
                    for k in range(2 * n + 1)
                ]
                for i in range(1, n + 1)
            ]
        )
        M1 = fmpq_mat(
            [
                [M0[i - 1, k] * (q if i - k > p else 1) for k in range(2 * n + 1)]
                for i in range(1, n + 1)
            ]
        )
        delta = M1 - M0
        r = delta.rank()
        kr = (delta * fmpq_mat(rows).transpose()).rank()
        result["perturbation"].append(
            dict(
                n=n,
                p=p,
                matrix_rank=r,
                kernel_restriction_rank=kr,
                intersection_dimension=n + 1 - kr,
            )
        )
        print("perturb", n, p, r, kr, flush=True)
    for name in ("mask0", "edgeR", "struct"):
        A, _, _ = point_matrix(n, bits_for(n, name))
        H = A.transpose().hnf()
        full = [i for i in range(H.nrows()) if any((H[i, k] for k in range(n)))]
        I = abs(int(fmpz_mat([[H[i, k] for k in range(n)] for i in full]).det()))
        gram = int((A * A.transpose()).det())
        square = Q(gram, comb(2 * n + 1, n) * I**2)
        rec = dict(
            n=n,
            word=name,
            image_index=I,
            squared_ratio_lower=[square.numerator, square.denominator],
            log2_ratio_lower=logq(square) / 2,
        )
        result["minor"].append(rec)
        print("minor-lower", n, name, round(logq(square) / 2, 3), flush=True)
OUT.write_text(json.dumps(result, indent=2) + "\n")
print(
    "PASS: exact kernels, independent spans, perturbation ranks, coarea lower bounds",
    flush=True,
)
