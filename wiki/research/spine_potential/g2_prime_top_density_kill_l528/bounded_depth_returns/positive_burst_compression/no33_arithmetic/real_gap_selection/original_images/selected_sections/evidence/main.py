"""Exact evidence for supported interior spans and endpoint source separation.

Checks 48 complete ternary endpoint rows and ten native structured/expensive
original pairs, 30 complete interior bases with exact lower-product
certificates, 24 native boundary replacements and 36 retained originals,
the complete 75582-coordinate counterexample, ten exact coarea identities,
149792 tropical profiles plus 400 larger profiles, and 153784 deletion ideals.
All retained rows are exact inputs, not cached success. Arithmetic is integer
or rational using python-flint; floating displays do not decide a claim.
Run from the repository root using uv run --no-sync python <this path>.
One thread, under 4 GiB, normally several minutes. --quick has the same
complete coverage. No uniform endpoint supplier, G4, actual-H2 acquisition,
language exclusion, or L528 is established by these finite checks.
"""

from __future__ import annotations
import itertools, json, math, random, sys, time
from pathlib import Path
from fractions import Fraction as F
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from selected_common import (
    ASSETS,
    require,
    point_matrix,
    digits,
    index_of,
    strip23,
    prefix,
    full_kernel,
    originals,
    fmpz_mat,
    fmpq,
    Fr,
    bits_for,
)
import edge_replacement, left_replacement, covolume, tropical


def read(name):
    return json.loads((ASSETS / name).read_text())


def endpoints():
    rows = read("endpoint_rows.json")
    native = read("endpoint_originals.json")
    require(len(rows) == 48 and len(native) == 10, "Exact finite endpoint domains")
    require({x["n"] for x in rows} == {4, 6, 8, 10, 12, 16}, "All endpoint orders")
    for rec in rows + native:
        n = rec["n"]
        b = rec["base"]
        h = b * b
        bits = rec["prefix"]
        row = list(map(int, rec["row"]))
        require(
            len(bits) == 9 * n + 2 and set(bits) <= {0, 1}, "Complete binary prefix"
        )
        if "word" in rec:
            require(
                bits == bits_for(n, rec["word"]),
                "Unchanged structured or expensive full prefix",
            )
        else:
            require(bits == prefix(n, rec["mask"]), "Exact local-mask prefix")
        A, o, s = point_matrix(n, bits, h)
        cut = fmpz_mat([[A[i, k] for k in range(1, 2 * n + 1)] for i in range(n)])
        ia = index_of(A)
        ic = index_of(cut)
        require(
            ia > 0 and ic % ia == 0 and ic // ia == int(rec["g0"]) == row[0] > 0,
            "Full primitive endpoint ideal",
        )
        aa, bb, ff, D = originals(n, bits, row, b)
        require(
            ff == F(*map(int, rec["F"])) and ff <= 2**n * row[0],
            "Exact dominated endpoint fibre",
        )
        require(aa - 129 * bb != 0, "Literal complete original off positive pin")
        q = F(8, h)
        z = F(128, b**5)
        C = 1 / (1 - z)
        r = z * q ** (7 * n)
        require(
            (129 + C) * 2**n * r / (1 - r) < 129 - C,
            "Exact uniform head-dominance guard",
        )
        E = 68 * n * n + 46 * n
        W = 120 * n * n + 75 * n + 7 + 3 * n * (n - 1) // 2
        payment = 2**W * h ** (n * n)
        price = 5 * ff * b**E * 8 ** (n * n)
        require(
            payment > price if b == 3 else payment < price,
            "Fully charged native price control",
        )
        if "originals" in rec:
            require(
                [aa, bb] == list(map(int, rec["originals"])) and D == rec["degree"],
                "Both retained original integers and degree",
            )
    # Unit native equation-image minor on the same full prefixes.
    for rec in rows:
        n = rec["n"]
        for b in (3, 5):
            A, _, _ = point_matrix(n, rec["prefix"], b * b)
            T = fmpz_mat([[A[n - 1 - a, 2 * c] for c in range(n)] for a in range(n)])
            diag = 1
            for a in range(n):
                require(int(T[a, a]) % b != 0, "Native unit diagonal")
                diag = diag * int(T[a, a]) % b
                require(
                    all(int(T[a, c]) % b == 0 for c in range(n) if abs(a - c) > 1),
                    "Native tridiagonal support",
                )
                if a + 1 < n:
                    require(
                        int(T[a, a + 1]) * int(T[a + 1, a]) % b == 0,
                        "Opposite unit edges conflict",
                    )
            require(int(T.det()) % b == diag, "Exact native unit determinant")


def interior_certificates():
    rows = read("interior_rows.json")
    keys = set()
    require(len(rows) == 30, "All labeled lower-product certificates")
    for rec in rows:
        n = rec["n"]
        N = 2 * n - 1
        r = n - 1
        bits = rec["prefix"]
        keys.add((n, tuple(bits)))
        A, o, s = point_matrix(n, bits, 9)
        Ai = fmpz_mat([[A[i, k] for k in range(1, 2 * n)] for i in range(n)])
        K = full_kernel(Ai)
        Z = fmpz_mat([[int(x) for x in v] for v in rec["rows"]])
        require(
            K.nrows() == r and Z.hnf() == K.hnf(),
            "Retained rows are the complete saturated interior lattice",
        )
        g = strip23(index_of(Ai))
        require(g == int(rec["g5"]), "Complete prime-to-six image content")
        top = rec["scale_exponent"]
        w = [s[k] - o[k] for k in range(1, 2 * n)]
        B = [[int(Z[i, j]) * 9 ** (top - w[j]) for j in range(N)] for i in range(r)]
        gram = [[fmpq(sum(a * b for a, b in zip(u, v))) for v in B] for u in B]
        mu = [[fmpq(0) for _ in range(r)] for _ in range(r)]
        D = []
        for i in range(r):
            for j in range(i):
                mu[i][j] = (
                    gram[i][j] - sum(mu[i][k] * mu[j][k] * D[k] for k in range(j))
                ) / D[j]
            dd = gram[i][i] - sum(mu[i][k] ** 2 * D[k] for k in range(i))
            require(dd > 0, "Exact positive Gram-Schmidt square")
            D.append(dd)
        low = fmpq(g * g)
        for d in sorted(D)[:-1]:
            low *= d
        low /= 9 ** (2 * top * (r - 1)) * N ** (r - 1)
        require(
            low * 2 ** (8 * n * n) >= 1,
            "Exact lower certificate for content times first n-2 minima",
        )
    require(len(keys) == 27, "Exactly 27 distinct interior profiles")


def boundary_replacements():
    for file, fn in [
        ("right_edge_rows.json", edge_replacement.calc),
        ("left_edge_rows.json", left_replacement.calc),
    ]:
        rows = read(file)
        require(len(rows) == 12, "Both native bases and six boundary orders")
        for rec in rows:
            now = fn(rec["n"], rec["h"])
            require(
                now["prefix"] == rec["prefix"]
                and now["replacement"] == rec["replacement"],
                "Complete explicit boundary replacement",
            )
    rows = read("edge_originals.json")
    require(len(rows) == 12, "Twelve native original cases")
    for rec in rows:
        pairs = []
        for row, held in zip(rec["point_rows"], rec["originals"]):
            aa, bb, ff, D = originals(
                rec["n"], rec["prefix"], list(map(int, row)), rec["base"]
            )
            require(
                [aa, bb] == list(map(int, held)), "Complete retained boundary originals"
            )
            pairs.append([aa, bb])
            n = rec["n"]
            b = rec["base"]
            W = 120 * n * n + 75 * n + 7 + 3 * n * (n - 1) // 2
            E = 68 * n * n + 46 * n
            require(
                2**W * b ** (2 * n * n) > 5 * ff * b**E * 8 ** (n * n)
                if b == 3
                else 2**W * b ** (2 * n * n) < 5 * ff * b**E * 8 ** (n * n),
                "Native boundary payment signs",
            )
        require(
            len(pairs) == 3 and fmpz_mat(pairs).rank() == 2,
            "Two independent complete originals",
        )


def exterior_counterexample():
    n = 10
    mask = 237124727
    A, o, s = point_matrix(n, prefix(n, mask), 9)
    cols = list(range(1, 2 * n))
    Ai = fmpz_mat([[A[i, k] for k in cols] for i in range(n)])
    ind = index_of(Ai)
    g = strip23(ind)
    require(g == 1, "Counterexample content")
    good = []
    count = 0
    for I in itertools.combinations(cols, n - 2):
        J = [k for k in cols if k not in I]
        ix = index_of(fmpz_mat([[A[i, k] for k in J] for i in range(n)]))
        require(ix > 0 and ix % ind == 0, "Full complementary image index")
        d = ix // ind
        weight = sum(s[k] - o[k] for k in I)
        count += 1
        if g * d * 2 ** (4 * n * n) >= 9**weight:
            good.append((I, d, weight))
    require(
        count == 75582
        and good
        == [
            (
                (1, 2, 3, 4, 5, 17, 18, 19),
                3390177395195569758611762998753252001452130304,
                173,
            )
        ],
        "Exactly one optimistically priced exterior form",
    )
    I, d, w = good[0]
    require(
        d * 2**400 < 8**4 * 9**w, "Even the one form fails after its Hadamard factor"
    )
    K = full_kernel(Ai)
    require(K.nrows() == 9, "Exterior dual dimension nine")
    require(
        fmpz_mat([[K[i, k - 1] for k in I] for i in range(9)]).rank() == 8,
        "The unique form is nonzero, hence spans rank one only",
    )


def local_volume():
    for n in (4, 6):
        rng = random.Random(937 + n)
        for mask in [0, 3 << (3 * n - 3)] + [
            rng.randrange(1 << (3 * n - 1)) for _ in range(3)
        ]:
            covolume.run(n, mask)
    count = 0
    for n in range(2, 7):
        for mask in range(1 << (3 * n - 1)):
            tropical.values(
                n, [(mask >> j) & 1 for j in range(3 * n - 1)], brute=n <= 3
            )
            count += 1
    require(count == 149792, "Complete small tropical domain")
    for n in (8, 16, 24, 40):
        rng = random.Random(1729 + n)
        for _ in range(100):
            tropical.values(n, [rng.randrange(2) for _ in range(3 * n - 1)])


def deletion_ideals():
    large = {r["n"]: r["masks"] for r in read("ideal_large_inputs.json")}
    expected = read("ideal_expected.json")
    total = 0
    for rec in expected:
        n = rec["n"]
        masks = range(1 << (3 * n - 1)) if n <= 6 else large[n]
        product = math.prod(9**j - 8**j for j in range(1, 2 * n + 1))
        maxg = (0, 0)
        maxv = (0, 0)
        count = 0
        for mask in masks:
            A, _, _ = point_matrix(n, prefix(n, mask), 9)
            ind = index_of(A)
            cut = index_of(
                fmpz_mat([[A[i, k] for k in range(1, 2 * n + 1)] for i in range(n)])
            )
            require(ind > 0 and cut % ind == 0, "Full deletion quotient")
            g = cut // ind
            odd = g
            v = 0
            while odd % 3 == 0:
                odd //= 3
                v += 1
            require(product % odd == 0 and v <= 6, "Finite repaired divisor check")
            require(g <= 9 ** (n * n // 2), "Finite quadratic size check")
            if g > maxg[0]:
                maxg = (g, mask)
            if v > maxv[0]:
                maxv = (v, mask)
            count += 1
        require(
            count == rec["checked"]
            and maxg == (int(rec["max_g0"]), rec["max_g0_mask"])
            and maxv == (rec["max_v3"], rec["max_v3_mask"]),
            "Exact domain and extremal witnesses",
        )
        total += count
    require(total == 153784, "Entire deletion-ideal input domain")
    for n, mask, want in [(3, 54, 81), (4, 204, 5), (6, 21845, 712385)]:
        A, _, _ = point_matrix(n, prefix(n, mask), 9)
        ind = index_of(A)
        cut = index_of(
            fmpz_mat([[A[i, k] for k in range(1, 2 * n + 1)] for i in range(n)])
        )
        narrow = 9 * math.prod(9**j - 8**j for j in range(1, n))
        require(
            cut // ind == want and narrow % want != 0,
            "Exact narrow-divisor counterexample",
        )


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, fn in [
        ("endpoint lifts and native unit minors", endpoints),
        ("complete interior lower certificates", interior_certificates),
        ("boundary spans and complete originals", boundary_replacements),
        ("exterior coordinate counterexample", exterior_counterexample),
        ("exact local volume and tropical cancellation", local_volume),
        ("deletion ideals and failed narrow divisor", deletion_ideals),
    ]:
        print("Checking " + name, flush=True)
        start = time.monotonic()
        try:
            fn()
        except Exception as exc:
            checker.check(name, False, str(exc))
        else:
            checker.check(name, True, f"{time.monotonic() - start:.1f} seconds")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
