"""First test of a complete interior-cut replacement, with original lifts."""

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
from weighted_points import (
    digits,
    P,
    Pricer,
    profile_pair,
    native_credit,
    window_ok,
    encode,
)

OUT = OUTPUT / "interior_repair.json"
results = []
for base in (3, 5):
    h = base * base
    for n in (4, 6, 8):
        bits = bits_for(n, "mask" + str(1 << 2 * n - 1))
        require(
            bits[8 * n] == 1 and sum(bits) == 1,
            "Exact obligation: bits[8 * n] == 1 and sum(bits) == 1",
        )
        A, o, s = point_matrix(n, bits, h)
        H, U = A.transpose().hnf(transform=True)
        require(
            U * A.transpose() == H and abs(U.det()) == 1,
            "Exact obligation: U * A.transpose() == H and abs(U.det()) == 1",
        )
        ii = [i for i in range(H.nrows()) if not any((H[i, k] for k in range(n)))]
        K = fmpz_mat([[U[i, k] for k in range(2 * n + 1)] for i in ii])
        w = [s[k] - o[k] for k in range(2 * n + 1)]
        top = max(w)
        W = fmpz_mat(
            [
                [K[i, k] * h ** (top - w[k]) for k in range(2 * n + 1)]
                for i in range(n + 1)
            ]
        )
        L, T = W.lll(transform=True)
        Z = T * K
        require(
            abs(T.det()) == 1
            and T * W == L
            and (A * Z.transpose() == fmpz_mat(n, n + 1)),
            "Exact obligation: abs(T.det()) == 1 and T * W == L and (A * Z.transpose() == fmpz_mat(n, n + 1))",
        )
        pr = Pricer(n, 0, bits)
        pairs = []
        F = []
        heights = []
        polys = []
        for i in range(n + 1):
            R = [
                P([0] * o[k] + list(digits(int(Z[i, k]), w[k], h).coeffs()))
                for k in range(2 * n + 1)
            ]
            require(window_ok(n, 0, R), "Exact obligation: window_ok(n, 0, R)")
            pairs.append(profile_pair(pr, R, base))
            polys.append(encode(R))
            F.append(max((Q(abs(int(Z[i, k])), h ** w[k]) for k in range(2 * n + 1))))
            heights.append(max((sum((abs(int(x)) for x in p.coeffs())) for p in R)))
        require(
            fmpz_mat(pairs).rank() == 2, "Exact obligation: fmpz_mat(pairs).rank() == 2"
        )
        ranked = sorted(range(n + 1), key=lambda i: F[i])
        pair = None
        for c, i in enumerate(ranked):
            for j in ranked[:c]:
                if pairs[i][0] * pairs[j][1] - pairs[i][1] * pairs[j][0]:
                    pair = [j, i]
                    break
            if pair:
                break
        require(pair, "Exact obligation: pair")
        credit = native_credit(n, 0, base)
        row = dict(
            base=base,
            n=n,
            complete_prefix=bits,
            full_span_log2F=logq(max(F)),
            pair=pair,
            pair_log2F=[logq(F[i]) for i in pair],
            pair_H=[heights[i] for i in pair],
            credit=credit,
            coefficient_surplus=[credit - log2(heights[i]) for i in pair],
            point_rows=[[int(Z[i, k]) for k in range(2 * n + 1)] for i in range(n + 1)],
            originals=[list(p) for p in pairs],
            integral_lifts=polys,
        )
        results.append(row)
        print(
            "interior",
            base,
            n,
            "fullF",
            round(row["full_span_log2F"], 3),
            "pairF",
            list(map(lambda x: round(x, 3), row["pair_log2F"])),
            "surplus",
            list(map(lambda x: round(x, 3), row["coefficient_surplus"])),
            flush=True,
        )
OUT.write_text(json.dumps(results, indent=2) + "\n")
print("PASS: complete saturated kernels, lifts, original pairs and native prices")
