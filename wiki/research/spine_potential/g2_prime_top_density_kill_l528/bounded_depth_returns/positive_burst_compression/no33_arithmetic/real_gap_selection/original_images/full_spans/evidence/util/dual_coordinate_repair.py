"""Test saturated coordinate characters against exact shorter dual witnesses."""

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
import random

OUT = OUTPUT / "dual_coordinate_repair.json"
records = []
for n in (4, 6, 8):
    rng = random.Random(73 + n)
    names = (
        ["mask0", "edgeR", "edgeRR", "struct"]
        + ["mask" + str(1 << j) for j in range(3 * n - 1)]
        + ["mask" + str(rng.randrange(1 << 3 * n - 1)) for _ in range(25)]
    )
    for name in names:
        A, o, s = point_matrix(n, bits_for(n, name))
        H, U = A.transpose().hnf(transform=True)
        require(
            U * A.transpose() == H and abs(U.det()) == 1,
            "Complete saturated point kernel",
        )
        idx = [i for i in range(H.nrows()) if not any((H[i, k] for k in range(n)))]
        K = fmpz_mat([[U[i, k] for k in range(2 * n + 1)] for i in idx])
        w = [s[k] - o[k] for k in range(2 * n + 1)]
        top = max(w)
        L0 = fmpz_mat(
            [
                [K[i, k] * 9 ** (top - w[k]) for k in range(2 * n + 1)]
                for i in range(n + 1)
            ]
        )
        L, LT = L0.lll(transform=True)
        require(LT * L0 == L and abs(LT.det()) == 1, "Full weighted lattice preserved")
        Lq = fmpq_mat(L)
        Gi = (Lq * Lq.transpose()).inv()
        Proj = Lq.transpose() * Gi * Lq
        dual = 9**top * Gi * Lq
        den = lcm(
            *(
                int(dual[i, k].denominator)
                for i in range(n + 1)
                for k in range(2 * n + 1)
            )
        )
        D0 = fmpz_mat(
            [[int(dual[i, k] * den) for k in range(2 * n + 1)] for i in range(n + 1)]
        )
        D, T = D0.lll(transform=True)
        require(
            T * D0 == D and abs(T.det()) == 1,
            "Exact obligation: T * D0 == D and abs(T.det()) == 1",
        )
        orth = []
        gs = []
        for i in range(n + 1):
            v = [Q(int(D[i, k]), den) for k in range(2 * n + 1)]
            for u, nn in zip(orth, gs):
                mu = sum((x * y for x, y in zip(v, u))) / nn
                v = [x - mu * y for x, y in zip(v, u)]
            nn = sum((x * x for x in v))
            require(nn > 0, "Exact obligation: nn > 0")
            orth.append(v)
            gs.append(nn)
        universal_lower = min(gs)
        ss = [
            Q(sum((int(D[i, k]) ** 2 for k in range(2 * n + 1))), den**2)
            for i in range(n + 1)
        ]
        best = min(ss)
        bi = ss.index(best)
        norms = []
        ideals = []
        for k in range(2 * n + 1):
            g = abs(reduce(gcd, (int(K[i, k]) for i in range(n + 1))))
            require(g, "Exact obligation: g")
            ideals.append(g)
            norms.append(
                Q(int(Proj[k, k].numerator), int(Proj[k, k].denominator))
                * Q(9 ** (2 * w[k]), g * g)
            )
        cn = min(norms)
        ci = norms.index(cn)
        gap = (logq(cn) - logq(best)) / 2
        rec = dict(
            n=n,
            word=name,
            coordinate_index=ci,
            log2_coordinate_to_candidate_ratio=gap,
            coordinate_min_squared=[cn.numerator, cn.denominator],
            dual_candidate_squared=[best.numerator, best.denominator],
            coordinate_ideals=ideals,
            dual_lower_squared=[universal_lower.numerator, universal_lower.denominator],
            C1_certified=universal_lower * 4**n >= cn,
            C2_certified=cn * 9 ** (2 * top) * 4**n >= 1,
        )
        if name == "edgeR":
            ideal = 9
            for j in range(1, n):
                ideal *= 9**j - 8**j
            require(ideals[0] == ideal, "Exact obligation: ideals[0] == ideal")
            rec["head_character_matches_candidate"] = norms[0] == best
            print(
                "edge head repair",
                n,
                rec["head_character_matches_candidate"],
                round(gap, 3),
                flush=True,
            )
        if gap > n:
            witness = [Q(int(D[bi, k]), den) for k in range(2 * n + 1)]
            require(
                all(
                    (
                        sum(
                            (
                                witness[k] * Q(int(K[i, k]), 9 ** w[k])
                                for k in range(2 * n + 1)
                            )
                        ).denominator
                        == 1
                        for i in range(n + 1)
                    )
                ),
                "Exact obligation: all((sum((witness[k] * Q(int(K[i, k]), 9 ** w[k]) for k in range(2 * n + 1))).denominator == 1 for i in range(n + 1)))",
            )
            rec["dual_witness"] = [[x.numerator, x.denominator] for x in witness]
        records.append(rec)
    rows = [r for r in records if r["n"] == n]
    worst = max(rows, key=lambda r: r["log2_coordinate_to_candidate_ratio"])
    print(
        "worst",
        n,
        worst["word"],
        round(worst["log2_coordinate_to_candidate_ratio"], 3),
        "tests",
        len(rows),
        "C1",
        sum((r["C1_certified"] for r in rows)),
        "C2",
        sum((r["C2_certified"] for r in rows)),
        flush=True,
    )
OUT.write_text(json.dumps(records, indent=2) + "\n")
print(
    "PASS: every recorded dual candidate and coordinate character is exact; minima unclaimed"
)
