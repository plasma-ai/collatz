"""Exact replay of affine dual and dyadic branch assets without a search dependency.

Author verification only. No optimizer, floating threshold, or cached result
is used for a mathematical assertion. Checks survive python -O.
"""

import json
from fractions import Fraction as Q
from pathlib import Path

from flint import fmpz_mat

from .arithmetic import CHECK

HERE = Path(__file__).resolve().parents[1] / "assets"
checks = 0


def require(value, message):
    global checks
    checks += 1
    if not CHECK.check(message, bool(value)):
        raise RuntimeError(message)


def conv(a, b, n):
    c = [0] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j, y in enumerate(b[: n - i]):
                if y:
                    c[i + j] += x * y
    return c


def point(P, m):
    return [sum(x * 2**a * 3 ** (m - 1 - a) for a, x in enumerate(p)) for p in P]


def full_norm(P):
    return sum(abs(x) * Q(2, 3) ** a for p in P for a, x in enumerate(p))


def dual(path):
    row = json.loads(path.read_text())
    c = row["c"]
    m = row["m"]
    s = row["surplus"]
    N = 2 * m - 2 + s
    fs = {1: c, 2: conv(c, c, len(c))}
    cols = [(j, a) for j in (1, 2) for a in range(m - 1)]
    jt = fmpz_mat([[fs[j][ell - a] for ell in range(m, N)] for j, a in cols])
    H, U = jt.hnf(transform=True)
    require(U * jt == H and abs(U.det()) == 1, "fresh unimodular kernel construction")
    zz = [i for i in range(U.nrows()) if not any(H[i, j] for j in range(H.ncols()))]
    forms = []
    for i in zz:
        P = [[0] * m for _ in range(3)]
        for k, (j, a) in enumerate(cols):
            P[j][a] = int(U[i, k])
        P[0] = [
            -sum(P[j][a] * fs[j][ell - a] for j, a in cols if a <= ell)
            for ell in range(m)
        ]
        forms.append(P)
    stored = row["basis"]
    require(len(forms) == len(stored), "entire lattice rank")
    require(
        fmpz_mat([[x for p in P for x in p] for P in forms]).hnf()
        == fmpz_mat([[x for p in P for x in p] for P in stored]).hnf(),
        "stored basis is the ENTIRE integral normal surplus lattice",
    )
    require(
        row["columns"]
        == [[j, a] for j in range(3) for a in range(m if j == 0 else m - 1)],
        "entire native weighted ambient space",
    )
    require(
        len(row["dual"]) == 3 * m - 2 and m == 56 and s in (10, 13),
        "full dual dimension and domain",
    )
    require(
        row["state"] == [1, 0, 1] and row["prime"] == 7,
        "specified normalized selected class",
    )
    p = row["prime"]
    lam = row["lambda_"]
    b = row["state"]
    d = list(map(Q, row["dual"]))
    ambient = row["columns"]
    for i, P in enumerate(stored):
        require(
            sum(P[j][a] * Q(2, 3) ** a * dd for (j, a), dd in zip(ambient, d))
            == Q(row["psi"][i], p),
            "exact ambient dual pairing",
        )
        im = point(P, m)
        require(
            (sum(lam[j] * im[j] * pow(2, -m, p) for j in range(3)) - row["psi"][i]) % p
            == 0,
            "specified affine character on full basis",
        )
    phase = sum(x * y for x, y in zip(lam, b)) % p
    require(phase == row["phase"] and phase != 0, "nontrivial target phase")
    dinf = max(map(abs, d))
    lower = Q(min(phase, p - phase), p) / dinf
    require(
        str(dinf) == row["dual_inf"] and lower == Q(row["lower"]),
        "exact l1 affine lower bound",
    )
    seed = row["seed"]
    im = point(seed, m)
    require(
        all(im[j] % p == pow(2, m, p) * b[j] % p for j in range(3)),
        "exact upper member in SAME class",
    )
    res = seed[0] + [0] * (N - m)
    for j in (1, 2):
        res = [x + y for x, y in zip(res, conv(seed[j], fs[j], N))]
    require(not any(res), "full upper seed surplus contact")
    require(lower <= full_norm(seed) == Q(row["upper"]), "valid lower/upper sandwich")
    print(path.name + ": entire-lattice affine sandwich verified", flush=True)


def branch(row):
    m = row["m"]
    d = m - 1
    N = 2 * d
    D = 2**N
    b = row["b"]
    C = int(row["C"])
    k = row["k"]
    c = row["c"]
    tau = list(map(int, row["tau"]))
    uu = list(map(int, row["integer_extension"]))
    cols = row["columns"]
    rho = Q(2, b)
    fs = [[1] + [0] * (N - 1), c, conv(c, c, N)]
    require(
        len(tau) == N and D == int(row["denominator"]),
        "exact tail length and denominator",
    )
    require(
        (C * b ** (N - 1) + sum(x * 2**a * b ** (N - 1 - a) for a, x in enumerate(c)))
        % D
        == 0,
        "complete source congruence",
    )
    for ell, t in enumerate(tau):
        require(
            (t - k * 2**ell * pow(b, d - ell - 1, D)) % D == 0,
            "closed-form dyadic tail",
        )
    norm2 = Q(0)
    for (j, a), u in zip(cols, uu):
        h = -int(j == 0 and a == d)
        lhs = Q(h, b) + u + Q(sum(fs[j][ell - a] * tau[ell] for ell in range(a, N)), D)
        raw = Q(k * b ** (d - 1) * (-C) ** j, D)
        require(lhs == rho**a * raw, "each full native column, including integer lift")
        norm2 += raw * raw
    require(norm2 == Q(row["raw_norm_squared"]), "complete source-dependent norm")
    if b == 3:
        require(Q(tau[-1], D) == Q(1, 2), "terminal half")
        require(
            all((3 * tau[ell + 1] - 2 * tau[ell]) % D == 0 for ell in range(N - 1)),
            "ternary tail recurrence",
        )
        if C > 0 and row["source"] != "nonliteral3":
            x = C - 1
            cc = [0] * N
            odd = even = 0
            while odd < N:
                if x % 2:
                    x = (3 * x + 1) // 2
                    odd += 1
                else:
                    cc[odd] += 2**even
                    x //= 2
                    even += 1
            require(cc == c, "positive finite literal realizer by ordinary iteration")


def main():
    for s in (10, 13):
        dual(HERE / f"dual_four_block_{s}.json")
    rows = json.loads((HERE / "dyadic_branch.json").read_text())["records"]
    for row in rows.values():
        branch(row)
    for name in ("unit327", "x27", "nonliteral3"):
        require(
            len({r["C"] for r in rows.values() if r["source"] == name}) == 1,
            "one fixed C across normal orders",
        )
    for m in (33, 43, 56):
        tails = [r["tau"][m:] for r in rows.values() if r["m"] == m and r["b"] == 3]
        require(
            all(t == tails[0] for t in tails), "native tail independent of C and source"
        )
    print(f"{checks} EXACT DUAL REPLAY CHECKS PASS", flush=True)


if __name__ == "__main__":
    main()
