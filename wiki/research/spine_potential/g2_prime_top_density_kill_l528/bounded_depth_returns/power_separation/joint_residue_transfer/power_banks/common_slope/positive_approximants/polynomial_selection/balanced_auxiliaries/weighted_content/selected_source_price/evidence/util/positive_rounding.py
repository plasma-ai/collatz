"""Complete-basis repair of expensive growing-order vertex certificates."""

from checks import require
import json
import random
import sys
from fractions import Fraction as Q
from math import comb, gcd, isqrt, log
from flint import fmpz_mat, fmpq_mat, fmpq
from positive_tools import lp
from arithmetic import rows, Case, orbit, dot
from growing_faces import lg


def kernel_lattice(A, n):
    AT = fmpz_mat(A).transpose()
    H, T = AT.hnf(transform=True)
    require("H == T * AT", H == T * AT)
    return [
        [int(T[i, j]) for j in range(n)]
        for i in range(n)
        if all((H[i, k] == 0 for k in range(H.ncols())))
    ]


def run(name, e, h, K, D, C=None):
    tags = []
    cols = []
    for d in range(1, D + 1):
        f = [(-1) ** i * comb(d, i) for i in range(d + 1)]
        for m in range(1, h + 2 - d):
            if C and sum((f[i] * C.ys[m + d - i] for i in range(d + 1))) <= 0:
                continue
            tags.append((m, d))
            cols.append(
                [sum((f[i] * e[m + d + k - i] for i in range(d + 1))) for k in range(K)]
            )
    mat = [[col[k] for col in cols] for k in range(K)]
    n = len(cols)
    seen = set()
    for it in range(12):
        ans = lp(
            [0 if j in seen else -1 for j in range(n)], mat + [[1] * n], [0] * K + [1]
        )
        require("ans.status == 0", ans.status == 0)
        nxt = {j for j, z in enumerate(ans.x) if z > 1e-08}
        if nxt <= seen:
            break
        seen |= nxt
    face = sorted(seen)
    size = len(face)
    A = [[row[j] for j in face] for row in mat]
    ans = lp(
        [0] * size + [-1],
        [row + [0] for row in A] + [[1] * size + [0]],
        [0] * K + [1],
        [[-int(i == j) for j in range(size)] + [1] for i in range(size)],
        [0] * size,
    )
    require("ans.status == 0 and ans.x[-1] > 0", ans.status == 0 and ans.x[-1] > 0)
    L = rows(fmpz_mat(kernel_lattice(A, size)).lll())
    Z = fmpq_mat(L)
    v0 = fmpq_mat(
        size,
        1,
        [
            fmpq(Q(str(float(z))).numerator, Q(str(float(z))).denominator)
            for z in ans.x[:size]
        ],
    )
    alpha = (Z * Z.transpose()).solve(Z * v0)
    v = [Q(int(x.p), int(x.q)) for x in (Z.transpose() * alpha).entries()]
    require("min(v) > 0", min(v) > 0)
    total = sum(v)
    v = [x / total for x in v]
    aa = [Q(int(x.p), int(x.q)) / total for x in alpha.entries()]
    E = [Q(sum((abs(z[j]) for z in L)), 2) for j in range(size)]
    N = int(max((x / y for x, y in zip(E, v)))) + 1
    rounded = [round(N * x) for x in aa]
    co = [sum((z * row[j] for z, row in zip(rounded, L))) for j in range(size)]
    require(
        "min(co) > 0 and all((dot(row, co) == 0 for row in A))",
        min(co) > 0 and all((dot(row, co) == 0 for row in A)),
    )
    mass = sum((sum(map(abs, z)) for z in L))
    delta = min(v)
    bound = 1 + Q(mass, 2) * (1 + 1 / delta)
    require("sum(co) <= bound", sum(co) <= bound)
    g = gcd(*co)
    co = [x // g for x in co]
    B = [0] * (h + 1)
    for c, j in zip(co, face):
        m, d = tags[j]
        start = h + 1 - m - d
        for i in range(d + 1):
            B[start + i] += c * (-1) ** i * comb(d, i)
    bg = gcd(*B)
    B = [x // bg for x in B]
    require(
        "all((sum((B[i] * e[n - i] for i in range(h + 1))) == 0 for n in range(h + 1, h + K + 1)))",
        all(
            (
                sum((B[i] * e[n - i] for i in range(h + 1))) == 0
                for n in range(h + 1, h + K + 1)
            )
        ),
    )
    margins = {}
    for key, (a, b) in dict(
        GE=(243, 128), L110=(9, 8), L11=(2187, 2048), T1=(3, 2), five=(5, 2)
    ).items():
        val = Q(a, b) ** (h + 1) * sum((B[i] * Q(b, a) ** i for i in range(h + 1)))
        require("val > 0", val > 0)
        margins[key] = (K * log(b) - lg(val)) / K
    out = dict(
        name=name,
        h=h,
        K=K,
        D=D,
        support=size,
        kernel_rank=len(L),
        Bmass=mass,
        log_delta=lg(delta),
        bound_log=lg(bound),
        H=sum(co),
        logH=log(sum(co)),
        coefficient_gcd=g,
        polynomial_gcd=bg,
        word_value_margin=margins,
    )
    if C:
        S = dot(B, C.src(h))
        require("S > 0 and S % C.b ** K == 0", S > 0 and S % C.b**K == 0)
        price, value, tail = C.price(B, h, K)
        charge = Q(S, C.b**K)
        require("price >= charge", price >= charge)
        out.update(
            charge=str(charge),
            log_price=lg(price),
            log_value=lg(value),
            log_tail=lg(tail),
        )
    return out


if __name__ == "__main__":
    K = 80
    h = 160
    D = 7
    N = 250
    square = [isqrt(n + 2) - isqrt(n + 1) for n in range(N)]
    rng = random.Random(11078)
    rand = [rng.randrange(2) for _ in range(270)]
    if len(sys.argv) == 1 or sys.argv[1] != "t1":
        for name, e in (("square", square), ("random", rand)):
            print(json.dumps(run(name, e, h, K, D)), flush=True)
    ys, e = orbit(1, 3, 2, 1, 250)
    xi = (
        1
        + Q(1, 3) * sum((v * Q(2, 3) ** j for j, v in enumerate(e)))
        + Q(2, 3) ** len(e)
    )
    C = Case("T1_actual", e, ys, 3, 2, 1, xi)
    print(json.dumps(run("T1_actual", e, 120, 118, 7, C)), flush=True)
