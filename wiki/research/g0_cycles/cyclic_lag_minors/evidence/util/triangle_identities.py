"""Verify the affine-row identities and run a broad triangle search on L2171.

(I1) rows r,s share lambda-block beta: det[1,x_i,x_{i+lam}]_{r,s,t} = 2^{-E_beta} (x_s-x_r) R_beta(t),
     R_beta(t) = 2^{E_beta} x_{t+lam} - 3^lam x_t - C_beta.
(I2) one-letter switch at position k (beta_k=b, t has a):
     R_beta(t) = 2^{E_p + a} 3^{lam-k-1} (2^{b-a}-1) x_{t+k+1}.
(I3) lam=1: det = (1/3) sum_cyc y_s y_t (2^{a_s}-2^{a_t}),  y = x_{.+1}.
(I4) v2(R_beta(t)) >= E_p + min(a,b) (common prefix p), v3(R_beta(t)) >= common suffix length.
"""

import sys, math, itertools, random
from fractions import Fraction as F

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from arithmetic import cycle, core6, v, N
from minor_windows import L2171, log2


def block(word, r, lam):
    K = len(word)
    return tuple((word[(r + j) % K] for j in range(lam)))


def CE(beta, mult=3, offset=1):
    C, E = (0, 0)
    for b in beta:
        C = mult * C + offset * (1 << E)
        E += b
    return (C, E)


def det3(rows):
    (a1, b1, c1), (a2, b2, c2), (a3, b3, c3) = rows
    return (
        a1 * (b2 * c3 - b3 * c2) - b1 * (a2 * c3 - a3 * c2) + c1 * (a2 * b3 - a3 * b2)
    )


def check(name, word, mult=3, offset=1, lams=(1, 2, 3, 4), sample=4000, seed=1):
    D, S, x = cycle(word, mult, offset)
    K = len(word)
    rng = random.Random(seed)
    triples = (
        list(itertools.combinations(range(K), 3))
        if K <= 40
        else [tuple(rng.sample(range(K), 3)) for _ in range(sample)]
    )
    stats = dict(I1=0, I2=0, I3=0, I4v2=0, I4v3=0)
    for lam in lams:
        blocks = [block(word, r, lam) for r in range(K)]
        for r, s, t in triples:
            d = det3([(F(1), x[i], x[(i + lam) % K]) for i in (r, s, t)])
            for p, q_, u in ((r, s, t), (r, t, s), (s, t, r)):
                if blocks[p] == blocks[q_] and blocks[u] != blocks[p]:
                    beta = blocks[p]
                    C, E = CE(beta, mult, offset)
                    R = (1 << E) * x[(u + lam) % K] - mult**lam * x[u] - C
                    perm_sign = {(r, s, t): 1, (r, t, s): -1, (s, t, r): 1}[p, q_, u]
                    if not perm_sign * d == F(1, 1 << E) * (x[q_] - x[p]) * R:
                        raise RuntimeError((name, lam, r, s, t))
                    stats["I1"] += 1
                    diffs = [j for j in range(lam) if beta[j] != blocks[u][j]]
                    k = diffs[0]
                    if len(diffs) == 1:
                        b, a = (beta[k], blocks[u][k])
                        Ep = sum(beta[:k])
                        rhs = (
                            F(2) ** (Ep + a)
                            * mult ** (lam - k - 1)
                            * (F(2) ** (b - a) - 1)
                            * x[(u + k + 1) % K]
                        )
                        if not R == rhs:
                            raise RuntimeError((name, lam, p, q_, u))
                        stats["I2"] += 1
                    Ep = sum(beta[:k])
                    m = min(beta[k], blocks[u][k])
                    suf = 0
                    while suf < lam and beta[lam - 1 - suf] == blocks[u][lam - 1 - suf]:
                        suf += 1
                    if R != 0:
                        if not v(R.numerator, 2) >= Ep + m:
                            raise RuntimeError((name, lam, "v2"))
                        if not v(R.numerator, abs(mult)) >= suf:
                            raise RuntimeError((name, lam, "v3"))
                        stats["I4v2"] += 1
                        stats["I4v3"] += 1
                    break
            if lam == 1:
                y = [x[(i + 1) % K] for i in (r, s, t)]
                aa = [word[i] for i in (r, s, t)]
                rhs = F(1, mult) * (
                    y[1] * y[2] * (2 ** aa[1] - 2 ** aa[2])
                    + y[2] * y[0] * (2 ** aa[2] - 2 ** aa[0])
                    + y[0] * y[1] * (2 ** aa[0] - 2 ** aa[1])
                )
                if True:
                    if not d == rhs:
                        raise RuntimeError((name, r, s, t))
                    stats["I3"] += 1
    print(f"{name}: identities hold; counts {stats}")


def broad_search(word, nsmall=60, lams=range(1, 9)):
    D, S, x = cycle(word)
    K = len(word)
    q = max((t.denominator for t in x))
    n = [int(t * q) for t in x]
    lq = math.log2(q)
    order = sorted(range(K), key=lambda i: x[i])[:nsmall]
    print(
        f"L2171 smallest labels: {[round(float(x[i]), 3) for i in order[:10]]} at {order[:10]}; max={float(max(x)):.4g}"
    )
    for lam in lams:
        blocks = [block(word, r, lam) for r in range(K)]
        best, bestnf, cnt, zero, nf = (None, None, 0, 0, 0)
        for r, s, t in itertools.combinations(order, 3):
            M = [(1, n[i], n[(i + lam) % K]) for i in (r, s, t)]
            d = det3(M)
            cnt += 1
            if d == 0:
                zero += 1
                continue
            ln = log2(core6(d)) - 2 * lq
            distinct = len({blocks[r], blocks[s], blocks[t]}) == 3
            if best is None or ln < best[0]:
                best = (ln, (r, s, t))
            if distinct:
                nf += 1
                if bestnf is None or ln < bestnf[0]:
                    bestnf = (ln, (r, s, t))
        print(
            f"  lam={lam}: {cnt} triples among {nsmall} smallest labels, zeros={zero}, min log2N={best[0]:.2f} at {best[1]}; pairwise-distinct-block triples={nf}, min log2N={(bestnf[0] if bestnf else None)} at {(bestnf[1] if bestnf else None)}"
        )


if __name__ == "__main__":
    check("19/5", [1, 1, 3], lams=(1, 2))
    check("5/7", [1, 3], lams=(1,))
    check("3x+5 clearing", [1, 1, 3], 3, 5, lams=(1, 2))
    check("3x-1 through 17", [1, 1, 1, 2, 1, 1, 4], 3, -1)
    check("neg 3x+1 through -17", [1, 1, 1, 2, 1, 1, 4], 3, 1)
    check("5x+1 through 13", [1, 1, 5], 5, 1, lams=(1, 2))
    check("5x+1 through 17", [1, 3, 3], 5, 1, lams=(1, 2))
    check("3x+59 cycle", [1, 2, 1, 2, 1, 3], 3, 59)
    check("L2171", L2171)
    broad_search(L2171)
