from checks import require
import math
from fractions import Fraction as F
from math import gcd
from flint import fmpz_mat, fmpq_mat, fmpq


def orbit(y0, a, b, M, n):
    ys, es, y = ([y0], [], y0)
    for _ in range(n):
        e = next((e for e in (0, 1) if (a * y + M * e) % b == 0), None)
        if e is None:
            break
        es.append(e)
        y = (a * y + M * e) // b
        ys.append(y)
    return (ys, es)


def rows(m):
    return [[int(m[i, j]) for j in range(m.ncols())] for i in range(m.nrows())]


def kernel_lattice(C, N):
    K = len(C)
    if K == 0:
        return [[int(i == j) for j in range(N)] for i in range(N)]
    mat = [
        [C[k][i] for k in range(K)] + [int(j == i) for j in range(N)] for i in range(N)
    ]
    Hm = fmpz_mat(mat).hnf()
    out = []
    for r in range(N):
        row = [int(Hm[r, j]) for j in range(K + N)]
        if all((v == 0 for v in row[:K])):
            out.append(row[K:])
    return out


def maxminor_gcd(Mat):
    """gcd of maximal minors of a full-row-rank k x n integer matrix (0 if rank<k)."""
    k = len(Mat)
    if k == 0:
        return 1
    T = fmpz_mat(Mat).transpose()
    if T.rank() < k:
        return 0
    Hm = T.hnf()
    d = 1
    for i in range(k):
        d *= int(Hm[i, i])
    return abs(d)


def detgram(V):
    m = fmpz_mat(V)
    return int((m * m.transpose()).det())


def lg(x):
    x = F(x)
    if x == 0:
        return None
    x = abs(x)
    return math.log2(x.numerator) - math.log2(x.denominator)


def dot(u, v):
    return sum((x * y for x, y in zip(u, v)))


class Case:
    def __init__(self, name, e, ys, a, b, M, xi):
        self.name, self.e, self.ys, self.a, self.b, self.M, self.xi = (
            name,
            e,
            ys,
            a,
            b,
            M,
            xi,
        )

    def contact(self, h, K):
        return [[self.e[k - i] for i in range(h + 1)] for k in range(h + 1, h + K + 1)]

    def src(self, h):
        return [self.ys[h + 1 - i] for i in range(h + 1)]

    def q(self, beta, h):
        a, b = (self.a, self.b)
        return sum((z * a ** (h - i) * b**i for i, z in enumerate(beta)))

    def price(self, beta, h, K):
        a, b, M = (self.a, self.b, self.M)
        qv = self.q(beta, h)
        Q = max(sum((z for z in beta if z > 0)), -sum((z for z in beta if z < 0)))
        value = self.xi * a * abs(qv) / F(b) ** (h + K + 1)
        tail = F(M * Q, (a - b) * a**K)
        return (value + tail, value, tail)

    def weighted(self, L, h, K):
        a, b, M = (self.a, self.b, self.M)
        ratio = self.xi * (a - b) * F(a) ** (K + 1) / (M * F(b) ** (h + K + 1))
        den, num = (ratio.denominator, ratio.numerator)
        lifted = [[den * z for z in beta] + [num * self.q(beta, h)] for beta in L]
        red = rows(fmpz_mat(lifted).lll())
        out = []
        for row in red:
            require(
                "all((z % den == 0 for z in row[:-1]))",
                all((z % den == 0 for z in row[:-1])),
            )
            out.append([z // den for z in row[:-1]])
        require("fmpz_mat(out).rank() == len(L)", fmpz_mat(out).rank() == len(L))
        return out


def ledger_row(C, h, K, nxt=True):
    """Joint ledger at one (h,K)."""
    b, M = C.b, C.M
    N = h + 1
    D = C.contact(h, K)
    s = C.src(h)
    W = [[C.e[1 + i + j] for j in range(K + 1)] for i in range(h)]
    wrank = fmpz_mat(W).rank()
    Dr = fmpz_mat(D).rank() if D else 0
    L = rows(fmpz_mat(kernel_lattice(D, N)).lll())
    Svals = [dot(z, s) for z in L]
    gam = gcd(*Svals)
    require("gam % b ** K == 0", gam % b**K == 0)
    qvals = [C.q(z, h) for z in L]
    gq = gcd(*qvals)
    img = rows(fmpz_mat([[qv, sv // b**K] for qv, sv in zip(qvals, Svals)]).hnf())
    img = [r for r in img if any(r)]
    D2 = abs(img[0][0] * img[1][1]) if len(img) == 2 else None
    cq = kernel_lattice([qvals], len(L))
    L0 = [[sum((c * z[i] for c, z in zip(cr, L))) for i in range(N)] for cr in cq]
    tv = []
    for z in L0:
        Sz = dot(z, s)
        require("Sz % (M * b ** K) == 0", Sz % (M * b**K) == 0)
        tv.append(-Sz // (M * b**K))
    t0 = gcd(*tv) if tv else 0
    cs = kernel_lattice([Svals], len(L))
    R = [[sum((c * z[i] for c, z in zip(cr, L))) for i in range(N)] for cr in cs]
    Rq = [C.q(z, h) for z in R]
    cz = kernel_lattice([Rq], len(R)) if R else []
    Z2 = [[sum((c * z[i] for c, z in zip(cr, R))) for i in range(N)] for cr in cz]
    rec = dict(
        case=C.name,
        h=h,
        K=K,
        window_rank=wrank,
        window_full=wrank == K + 1,
        contact_row_rank=Dr,
        rank_Lambda=len(L),
        rank_R=len(R),
        rank_Lambda0=len(L0),
        rank_Z2=len(Z2),
        source_gcd_over_bK=gam // b**K,
        q_gcd=gq,
        t_gcd=t0,
        image_index=D2,
        D2_equals_M_t0_gq=D2 == M * t0 * gq if D2 else None,
    )
    GL = detgram(L)
    Lm = fmpq_mat(fmpz_mat(L))
    sv = fmpq_mat(len(s), 1, [fmpq(v) for v in s])
    Gm = Lm * Lm.transpose()
    proj = Lm * sv
    sigma2 = (proj.transpose() * Gm.solve(proj))[0, 0]
    sigma2 = F(int(sigma2.p), int(sigma2.q))
    GR = detgram(R) if R else 1
    rec["covol_identity"] = F(GR) * gam**2 == F(GL) * sigma2
    rec["log2_covol_Lambda"] = 0.5 * math.log2(GL)
    rec["log2_sigma"] = 0.5 * lg(sigma2)
    rec["log2_altitude"] = math.log2(gam) - 0.5 * lg(sigma2)
    rec["log2_bK"] = K * math.log2(b)
    rec["content_gK"] = maxminor_gcd(D) if D else 1
    if nxt and h + K + 1 < len(C.e) and R:
        new = [C.e[h + K + 1 - i] for i in range(N)]
        ev = [dot(z, new) for z in R]
        jK = gcd(*ev)
        rec["next_defect_gcd"] = jK
        rec["b_divides_next"] = jK % b == 0
    else:
        rec["next_defect_gcd"] = "unguarded"
    Wb = C.weighted(L, h, K)
    best = None
    nz = []
    for z in Wb:
        Sz = dot(z, s)
        tot, val, tail = C.price(z, h, K)
        require(
            "Sz % b ** K == 0 and tot >= F(abs(Sz), b ** K)",
            Sz % b**K == 0 and tot >= F(abs(Sz), b**K),
        )
        if tot < 1:
            require("Sz == 0", Sz == 0)
        if Sz:
            nz.append(z)
    cand = list(nz)
    for i in range(len(Wb)):
        for j in range(i + 1, len(Wb)):
            for sg in (1, -1):
                z = [x + sg * y for x, y in zip(Wb[i], Wb[j])]
                if dot(z, s):
                    cand.append(z)
    for z in cand:
        tot = C.price(z, h, K)[0]
        if best is None or tot < best[0]:
            best = (tot, z)
    tot, val, tail = C.price(best[1], h, K)
    Sb = dot(best[1], s)
    rec.update(
        paid_rows=sum((C.price(z, h, K)[0] < 1 for z in Wb)),
        weighted_rows=len(Wb),
        nonzero_rows=len(nz),
        best_nonzero_price_log2=lg(tot),
        best_value_log2=lg(val),
        best_tail_log2=lg(tail),
        best_charge=Sb // b**K,
        best_q=C.q(best[1], h),
        best_norm1=sum(map(abs, best[1])),
    )
    return rec


def trace_word(m=7, poly=131):

    def mul(x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x & 1 << m:
                x ^= poly
        return z

    P = (1 << m) - 1
    els, x = ([], 1)
    for _ in range(P):
        els.append(x)
        x = mul(x, 2)
    word = []
    for u in els:
        z, t = (0, u)
        for _ in range(m):
            z ^= t
            t = mul(t, t)
        word.append(z)
    return word
