"""Exact content quotient and paid tests in repeated-pattern two-free kernels.

All contacts are complete blocks. HNF certifies a saturated coefficient
kernel; elementary Smith operations certify maximum content away from 6.
No finite direction search is an asymptotic bound.
"""

from checks import require
import itertools
import json
import math
import sys
from pathlib import Path
from flint import fmpq as Q, fmpq_mat, fmpz, fmpz_mat, ctx

ctx.threads = 1
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parents[1] / "output"
OLD = HERE
import candidates as r


def away6(n):
    n = abs(int(n))
    require(n, "n")
    n >>= (n & -n).bit_length() - 1
    n = fmpz(n)
    power, powers = (fmpz(3), [])
    while n % power == 0:
        n //= power
        powers.append(power)
        power *= power
    for power in reversed(powers):
        if n % power == 0:
            n //= power
    return int(n)


def logq(x):
    x = Q(x)
    return math.log2(abs(int(x.p))) - math.log2(int(x.q))


def matmul(A, B):
    return [[sum((a * b for a, b in zip(row, col))) for col in zip(*B)] for row in A]


def smith2(P):
    A = [list(row) for row in P]
    U, V = ([[1, 0], [0, 1]], [[1, 0], [0, 1]])

    def rowadd(i, j, k):
        A[i] = [a + k * b for a, b in zip(A[i], A[j])]
        U[i] = [a + k * b for a, b in zip(U[i], U[j])]

    def coladd(i, j, k):
        for M in (A, V):
            for row in M:
                row[i] += k * row[j]

    while True:
        if not A[0][0]:
            if A[1][0]:
                A[0], A[1] = (A[1], A[0])
                U[0], U[1] = (U[1], U[0])
            else:
                for M in (A, V):
                    for row in M:
                        row[0], row[1] = (row[1], row[0])
        if A[1][0]:
            rowadd(1, 0, -(A[1][0] // A[0][0]))
            if A[1][0]:
                A[0], A[1] = (A[1], A[0])
                U[0], U[1] = (U[1], U[0])
            continue
        if A[0][1]:
            coladd(1, 0, -(A[0][1] // A[0][0]))
            if A[0][1]:
                for M in (A, V):
                    for row in M:
                        row[0], row[1] = (row[1], row[0])
            continue
        if A[1][1] % A[0][0]:
            rowadd(0, 1, 1)
            continue
        break
    require(matmul(matmul(U, P), V) == A, "matmul(matmul(U, P), V) == A")
    require(
        abs(int(fmpz_mat(U).det())) == abs(int(fmpz_mat(V).det())) == 1,
        "abs(int(fmpz_mat(U).det())) == abs(int(fmpz_mat(V).det())) == 1",
    )
    require(
        abs(A[0][0]) == math.gcd(*(x for row in P for x in row)),
        "abs(A[0][0]) == math.gcd(*(x for row in P for x in row))",
    )
    return (abs(A[0][0]), abs(A[1][1]), U, V)


def build(old):
    ds, m, N = (old["depths"], old["m"], old["N"])
    starts = old["starts"][:m]
    print("begin", m, N, starts, flush=True)
    p = starts[0] - 1
    a, S = r.series(ds, 0, len(ds) - 1)
    C = [
        [sum((a[k - i] for k in range(s, t))) for i in range(m + 1)]
        for s, t in zip(starts, starts[1:])
    ]
    E = [[Q(1)] * (m + 1), [-sum(a[: p - i + 1]) for i in range(m + 1)]]
    patterns = [[S[s - i] - S[s] + i * ds[s] for i in range(m + 1)] for s in starts]
    repeated_pattern = all((P == patterns[0] for P in patterns))
    D = fmpq_mat(C + E).det()
    predicted = away6(D.p)
    require(away6(D.q) == 1, "away6(D.q) == 1")
    if repeated_pattern:
        vandermonde = math.prod(
            (
                3 ** (ds[t] - ds[s]) - 2 ** (ds[t] - ds[s])
                for s, t in itertools.combinations(starts, 2)
            )
        )
        require(predicted == vandermonde, "predicted == vandermonde")
    signatures = [[S[s - i] % N for i in range(m + 1)] for s in starts]
    require(
        all((sig == signatures[0] for sig in signatures)),
        "all((sig == signatures[0] for sig in signatures))",
    )
    modular_divisor = (3**N - 2**N) ** (m - 1)
    require(predicted % modular_divisor == 0, "predicted % modular_divisor == 0")
    Cint = []
    for row in C:
        den = math.lcm(*(int(x.q) for x in row))
        require(away6(den) == 1, "away6(den) == 1")
        Cint.append([int(x * den) for x in row])
    HNF, transformation = fmpz_mat(Cint).transpose().hnf(transform=True)
    require(
        transformation * fmpz_mat(Cint).transpose() == HNF,
        "transformation * fmpz_mat(Cint).transpose() == HNF",
    )
    require(abs(int(transformation.det())) == 1, "abs(int(transformation.det())) == 1")
    require(
        all((not HNF[i, j] for i in range(m - 1, m + 1) for j in range(m - 1))),
        "all((not HNF[i, j] for i in range(m - 1, m + 1) for j in range(m - 1)))",
    )
    K = [[int(transformation[j, i]) for j in range(m - 1, m + 1)] for i in range(m + 1)]
    require(
        all((not x for row in matmul(Cint, K) for x in row)),
        "all((not x for row in matmul(Cint, K) for x in row))",
    )
    require(
        math.gcd(
            *(
                int(fmpz_mat([K[i], K[j]]).det())
                for i, j in itertools.combinations(range(m + 1), 2)
            )
        )
        == 1,
        "math.gcd(*(int(fmpz_mat([K[i], K[j]]).det()) for i, j in itertools.combinations(range(m + 1), 2))) == 1",
    )
    local = matmul(E, K)
    original = [[-81 * x for x in local[0]], [-81 * x + 16 * y for x, y in zip(*local)]]
    clearing = math.lcm(*(int(x.q) for row in original for x in row))
    P = [[int(x * clearing) for x in row] for row in original]
    w = [S[k] + k for k in range(len(S))]
    source_precision = 4 + sum((w[s - j - 1] for j, s in enumerate(starts)))
    source_precision -= sum((w[s - j - 2] for j, s in enumerate(starts[:-1])))
    require(
        r.v2(int(fmpz_mat(P).det())) == source_precision,
        "r.v2(int(fmpz_mat(P).det())) == source_precision",
    )
    s1, s2, U, V = smith2(P)
    delta = math.gcd(
        *(
            int(fmpz_mat([[row[i] for i in I] for row in Cint]).det())
            for I in itertools.combinations(range(m + 1), m - 1)
        )
    )
    gamma = 0
    for e in E:
        for I in itertools.combinations(range(m + 1), m):
            minor = fmpq_mat([[row[i] for i in I] for row in C + [e]]).det()
            if minor:
                require(away6(minor.q) == 1, "away6(minor.q) == 1")
                gamma = math.gcd(gamma, int(minor.p))
    delta6, gamma6 = (away6(delta), away6(gamma))
    require(
        predicted == delta6 * away6(s1) * away6(s2),
        "predicted == delta6 * away6(s1) * away6(s2)",
    )
    require(predicted == gamma6 * away6(s2), "predicted == gamma6 * away6(s2)")
    H = S[starts[-1] + 1] + starts[-1] + 400
    extension_cutoff = S[-1] + len(S) - 1 - 4
    longer = ds + [ds[-1] + i + 1 for i in range(1000)]
    source, Fval = (r.fast_source(longer, H), r.fast_series(longer, H))
    weights = [Q(162) + 16 * sum(a[: p - i + 1]) for i in range(m + 1)]

    def measure(t, label):
        common = math.gcd(*t)
        require(common, "common")
        t = [x // common for x in t]
        b = [sum((x * y for x, y in zip(row, t))) for row in K]
        require(math.gcd(*b) == 1, "math.gcd(*b) == 1")
        x, y = [sum((x * y for x, y in zip(row, b))) for row in E]
        measured = r.measure([y, x], (1, 0, 0), 4, source, Fval, H)
        raw, clear, content = r.primitive([-81 * x, -81 * x + 16 * y])
        require(
            raw == list(reversed(list(map(int, measured["coefficients"])))),
            "raw == list(reversed(list(map(int, measured['coefficients']))))",
        )
        paid = Q(clear, content) * sum((abs(z) * w for z, w in zip(b, weights)))
        require(
            paid >= sum((abs(z) for z in raw)), "paid >= sum((abs(z) for z in raw))"
        )
        require(
            measured["precision"] < extension_cutoff,
            "measured['precision'] < extension_cutoff",
        )
        lc, lclear, lg = r.primitive([x, y])
        require(away6(content) == away6(lg), "away6(content) == away6(lg)")
        measured.update(
            label=label,
            parameters=list(map(str, t)),
            polynomial_lift=list(map(str, b)),
            paid_clearing=str(clear),
            paid_content=str(content),
            content_away6=str(away6(content)),
            paid=str(paid),
            paid_gain=measured["precision"] - logq(paid),
            original_root=str(Q(-raw[1], raw[0])) if raw[0] else None,
        )
        return measured

    directions = [measure([V[0][j], V[1][j]], f"smith_{j + 1}") for j in range(2)]
    require(
        int(directions[1]["content_away6"]) == away6(s2),
        "int(directions[1]['content_away6']) == away6(s2)",
    )
    ratio = away6(s2) // away6(s1)
    lattice = [[V[0][0] * ratio, V[1][0] * ratio], [V[0][1], V[1][1]]]
    T = [[w * x for x in row] for w, row in zip(weights, K)]

    def image(v):
        return [sum((x * y for x, y in zip(row, v))) for row in T]

    def dot(v, w):
        return sum((x * y for x, y in zip(v, w)))

    x, y = lattice
    ix, iy = (image(x), image(y))
    den = math.lcm(*(int(z.q) for row in (ix, iy) for z in row))
    embedded = fmpz_mat([[int(z * den) for z in row] for row in (ix, iy)])
    reduced, reduction = embedded.lll(transform=True)
    require(
        reduction * embedded == reduced and abs(int(reduction.det())) == 1,
        "reduction * embedded == reduced and abs(int(reduction.det())) == 1",
    )
    transformed = matmul(
        [[int(reduction[i, j]) for j in range(2)] for i in range(2)], lattice
    )
    x, y = transformed
    ix, iy = (image(x), image(y))
    for _ in range(100):
        nx, ny = (dot(ix, ix), dot(iy, iy))
        if ny < nx:
            x, y, ix, iy = (y, x, iy, ix)
            nx = ny
        quotient = (2 * dot(ix, iy) + nx) / (2 * nx)
        q = int(quotient.p) // int(quotient.q)
        if not q:
            break
        y = [a - q * b for a, b in zip(y, x)]
        iy = [a - q * b for a, b in zip(iy, ix)]
    else:
        raise AssertionError("reduction bound")
    seen = set()
    for i, j in itertools.product(range(-2, 3), repeat=2):
        if not i and (not j) or math.gcd(i, j) != 1:
            continue
        t = [i * a + j * b for a, b in zip(x, y)]
        g = math.gcd(*t)
        t = tuple((a // g for a in t))
        if t[0] < 0 or (not t[0] and t[1] < 0):
            t = tuple((-a for a in t))
        if t in seen:
            continue
        seen.add(t)
        directions.append(measure(t, f"reduced_{i}_{j}"))
    record = dict(
        m=m,
        N=N,
        starts=starts,
        depths=ds,
        repeated_pattern=repeated_pattern,
        patterns=patterns,
        modular_divisor=str(modular_divisor),
        H=source_precision,
        nodes=[ds[s] for s in starts],
        boundary_divisor=str(predicted),
        coefficient_minor_divisor=str(delta6),
        mixed_minor_divisor=str(gamma6),
        smith1_away6=str(away6(s1)),
        smith2_away6=str(away6(s2)),
        saturated_kernel=[[str(x) for x in row] for row in K],
        original_image=[[str(x) for x in row] for row in P],
        image_clearing=str(clearing),
        smith_right=V,
        weights=list(map(str, weights)),
        directions=directions,
    )
    best = max(directions, key=lambda row: row["paid_gain"])
    print(
        "two-free",
        m,
        N,
        "nodes",
        record["nodes"],
        "boundary/coeff/mixed/s1/s2 bits",
        *[
            round(math.log2(int(record[key])), 3)
            for key in (
                "boundary_divisor",
                "coefficient_minor_divisor",
                "mixed_minor_divisor",
                "smith1_away6",
                "smith2_away6",
            )
        ],
        "best paid",
        round(best["paid_gain"], 3),
        "max-content paid",
        round(directions[1]["paid_gain"], 3),
        flush=True,
    )
    return record


def main():
    old = json.loads((OLD / "strong_modular.json").read_text())
    path = HERE / "two_free.json"
    output = []
    completed = {(r["m"], r["N"]) for r in output}
    for row in old:
        if "missing_through" not in row and (row["m"], row["N"]) not in completed:
            output.append(build(row))
            path.write_text(json.dumps(output))


if __name__ == "__main__":
    main()
