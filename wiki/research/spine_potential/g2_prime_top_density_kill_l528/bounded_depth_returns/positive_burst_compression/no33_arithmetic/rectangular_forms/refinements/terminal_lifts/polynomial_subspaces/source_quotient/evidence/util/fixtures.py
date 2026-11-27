"""Check retained vectors and rational shears, not their discovery summaries."""

import json
import math
import random
from collections import Counter
from pathlib import Path

import flint
from common import (
    data,
    det_poly,
    details,
    gcd_test,
    pair_columns,
    require,
    rows_int,
    setup,
    tail,
    v,
)
from prefix import evaluate, prepare, trunc
from quotient import actual_minimum, reduce2, sat_kernel

ASSETS = Path(__file__).resolve().parent.parent / "assets"


def read(name):
    return json.loads((ASSETS / name).read_text())


def check_domain(word, n, cols):
    require(n >= 2 and len(word) >= 19 * n, "complete prefix and window")
    require(all(type(x) is int and x in (0, 1) for x in word), "binary bits")
    require(
        cols == sorted(set(cols)) and 0 <= cols[0] <= cols[-1] <= 2 * n,
        "original support",
    )


def check_kernel(K, word, n, cols, saturated=False):
    check_domain(word, n, cols)
    require(
        all(len(r) == len(cols) and all(type(x) is int for x in r) for r in K),
        "integer vector dimensions",
    )
    u = setup(word, n)[2]
    rows = flint.fmpz_mat(rows_int(n, u, cols, range(1, n + 1)))
    matrix = flint.fmpz_mat(K)
    require(not any(matrix * rows.transpose()), "exact gap equations")
    require(matrix.rank() == len(K), "independent integer directions")
    if saturated:
        H = matrix.transpose().hnf()
        require(
            all(
                H[i, j] == int(i == j)
                for i in range(H.nrows())
                for j in range(H.ncols())
            ),
            "full joint saturation",
        )
        require(len(K) == len(cols) - rows.rank(), "whole selected-support kernel")


def pair_values(K, word, n, cols):
    Ac, Bc, E = pair_columns(word, n, cols)
    return [
        (sum(x * y for x, y in zip(r, Ac)), sum(x * y for x, y in zip(r, Bc)))
        for r in K
    ], E


def two_place():
    for n in (6, 9, 12):
        a = read(f"two_place_{n}.json")
        word, cols, T, U, r = (a[k] for k in ("word", "cols", "T", "U", "mixed"))
        require(word == data("tm", n), "same infinite Thue-Morse word")
        check_kernel([r, U], word, n, cols)
        M, C, u, _ = setup(word, n)
        root = [
            3 ** (2 * M + 5) * (T[k - 1] if k else 0) - 2 ** (3 * M + 7) * T[k]
            for k in cols
        ]
        pairs, E = pair_values([root, U, r], word, n, cols)
        require(pairs[0] == (0, 0) and pairs[1] != (0, 0), "exact zero-pair component")
        rec = a["record"]
        raw = [x + 2 ** rec["e2"] * 3 ** rec["e3"] * y for x, y in zip(root, U)]
        g = math.gcd(*raw)
        require(
            r == [x // g for x in raw] and math.gcd(*r) == 1,
            "complete primitive division",
        )
        dr = details(r, cols, word, n)
        require(all(dr[k] == rec[k] for k in dr), "recomputed head record")
        tv, ta = tail(r, cols, u, n + 1)
        require(tv - ta == rec["tail_delta"] >= 51 * n + 10, "tail test fails")
        require(dr["delta"] >= dr["margin"] and dr["paid"], "head fails at paid height")
        require(
            all(gcd_test(r, word, n, p) == 0 for p in (101, 1009)), "coprime Pade pair"
        )
        ur = details(U, cols, word, n)
        ut, ua = tail(U, cols, u, n + 1)
        require(
            ur["paid"] and ur["delta"] < ur["margin"] and ut - ua < 51 * n + 10,
            "paid companion repairs both tests",
        )
        require(
            pairs[1][0] * pairs[2][1] == pairs[2][0] * pairs[1][1], "same source line"
        )


def even_vectors():
    for name in ("tm", "p10", "rnd"):
        for n in (3, 6, 12, 24, 36):
            a = read(f"even_vector_{name}_{n}.json")
            word, cols, r = a["word"], a["cols"], a["r"]
            require(
                word == data(name, n) and cols == list(range(0, 2 * n + 1, 2)),
                "exact even-column instance",
            )
            check_kernel([r], word, n, cols, saturated=True)
            A, B = pair_values([r], word, n, cols)[0][0]
            M, C, u, _ = setup(word, n)
            L = M - 2 * n
            require(
                A and B and v(A, 3) - v(B, 3) == -L * L - 4 * L - 2 * C[L],
                "uniform even-column negative three-adic slope",
            )
            tv, ta = tail(r, cols, u, n + 1)
            require(tv == ta, "unique first-tail valuation")
            V = 3 * (M * (M - 1) // 2 + C[M] + M * (n + 1)) + 7 * (M + n + 1) + tv
            g = math.gcd(A, B)
            Vp = V - v(g, 2)
            height = max(abs(A // g), abs(B // g))
            bound = 9 ** (n * n + 1) * 2 ** (16 * n * n)
            s = a["summary"]
            require(
                max(map(abs, r)).bit_length() == s["vector_bits"],
                "actual coefficient height",
            )
            require(
                (max(map(abs, r)) <= bound) == s["vector_paid"],
                "complete coefficient price",
            )
            require(
                V == s["exact_tail_precision"] and Vp == s["primitive_precision"],
                "all-prime primitive precision",
            )
            require(
                height.bit_length() == s["primitive_height_bits"],
                "primitive pair height",
            )
            require(
                Vp - height.bit_length() == s["primitive_margin_lower"],
                "exact primitive margin interval",
            )


def companions():
    for name, n, count in (
        ("rnd", 24, 1),
        ("tm", 36, 1),
        ("rnd", 36, 1),
        ("rnd", 36, 2),
    ):
        a = read(f"even_companion_{name}_{n}_{count}.json")
        word, cols, K, s = a["word"], a["cols"], a["K"], a["summary"]
        require(word == data(name, n), "same fixed-word prefix")
        require(
            cols == sorted(list(range(0, 2 * n + 1, 2)) + s["added"]),
            "specified odd companions",
        )
        check_kernel(K, word, n, cols, saturated=True)
        pairs, _ = pair_values(K, word, n, cols)
        bound = 9 ** (n * n + 1) * 2 ** (16 * n * n)
        paid_pairs = []
        for r, (A, B), rec in zip(K, pairs, s["records"]):
            paid = max(map(abs, r)) <= bound
            require(
                max(map(abs, r)).bit_length() == rec["bits"] and paid == rec["paid"],
                "joint basis price",
            )
            require(
                A and B and v(A, 3) - v(B, 3) == rec["ratio_v3"] < 0,
                "source-avoiding companion",
            )
            if paid:
                paid_pairs.append([A, B])
        rank = flint.fmpz_mat(paid_pairs).rank() if paid_pairs else 0
        require(rank == s["paid_pair_rank"], "actual paid pair rank")


def quotient_case(name, n):
    a = read(f"quotient_{name}_{n}.json")
    word, record = a["word"], a["record"]
    require(word == data(name, n), "fixed infinite word for quotient")
    M, C, u, _ = setup(word, n)
    cols = list(range(2 * n + 1))
    rows = rows_int(n, u, cols, range(1, n + 1))
    rows = [[x // math.gcd(*r) for x in r] for r in rows]
    K = sat_kernel(rows)
    check_kernel(K, word, n, cols, saturated=True)
    matrix = flint.fmpz_mat(K)
    G = matrix * matrix.transpose()
    pairs, E = pair_values(K, word, n, cols)
    ga = math.gcd(*(a for a, _ in pairs))
    gb = math.gcd(*(b for _, b in pairs))
    I = flint.fmpz_mat([[a // ga, b // gb] for a, b in pairs])
    require(I.rank() == 2, "rank-two source image")
    HH = I.hnf()
    H = [[int(HH[i, j]) for j in range(2)] for i in range(2)]
    require(H[0][0] == 1 and H[1][0] == 0, "primitive first image coordinate")
    S = (
        flint.fmpq_mat(I.transpose()) * flint.fmpq_mat(G).inv() * flint.fmpq_mat(I)
    ).inv()
    alpha, beta = v(ga, 3), v(gb, 3)
    T = beta - alpha
    minimum, Hr, _ = reduce2([[3**T * x for x in H[0]], H[1]], S)
    budget = (2 * n + 1) * (9 ** (n * n + 1) * 2 ** (16 * n * n)) ** 2
    require(minimum > budget, "exact quotient exclusion, finite instance")
    require(
        T == record["power"] and alpha == record["gA"] and beta == record["betaB"],
        "exact three-adic image ideals",
    )
    lower = int(minimum.p).bit_length() - int(minimum.q).bit_length() - 1
    require(
        lower == 2 * record["projected_norm_bits_lower"],
        "certified logarithmic lower endpoint",
    )
    area2 = (flint.fmpq_mat(Hr) * S * flint.fmpq_mat(Hr.transpose())).det()
    L = 16 * n
    low = L * L + 4 * L + 2 * C[L] - 8 * n * n // 3
    root_a, root_b = 2 ** (3 * M + 7), 3 ** (2 * M + 5)
    area_lower2 = flint.fmpq(
        3 ** (2 * low),
        (root_a + root_b) ** (2 * (n - 1)) * (2 * n) * 9 ** (2 * (2 * n * n - n)),
    )
    require(area2 >= area_lower2 > budget**2, "full quotient area and theorem bound")


def prefix_cases():
    for n in (3, 6):
        obj = prepare(n)
        word, L = obj["word"], obj["L"]
        rng = random.Random(41012)
        weight = sum(word[:L])
        candidates = [
            word[:],
            [1] * weight + [0] * (L - weight) + word[L:],
            [0] * (L - weight) + [1] * weight + word[L:],
        ]
        for _ in range(48):
            head = word[:L]
            rng.shuffle(head)
            candidates.append(head + word[L:])
        records = read(f"prefix_shape_{n}.json")["records"]
        require(
            len(records) == len(candidates) == 51,
            "complete prefix permutation coverage",
        )
        for i, (candidate, expected) in enumerate(zip(candidates, records)):
            now = evaluate(obj, candidate, verify=True)
            require(all(now[k] == expected[k] for k in now), f"prefix shear {n}:{i}")
            require(
                now["passes"] and now["actual_passes"], "both finite source exclusions"
            )


def relaxed_prefix():
    a = read("relaxed_prefix_6.json")
    word, r, n = a["word"], a["r"], 6
    delta = flint.fmpq(*map(int, a["delta"]))
    M, C, u, _ = setup(word, n)
    cols, L = list(range(2 * n + 1)), M - 2 * n
    check_kernel([r], word, n, cols)
    bound = 9 ** (n * n + 1) * 2 ** (16 * n * n)
    require(
        max(map(abs, r)) <= bound and math.gcd(*r) == 1,
        "paid primitive relaxed witness",
    )
    F = trunc(word, L)
    weight = C[L]
    lo = trunc([1] * weight + [0] * (L - weight) + word[L:], L)
    hi = trunc([0] * (L - weight) + [1] * weight + word[L:], L)
    require(lo <= F + delta <= hi, "inside exact admissible real-prefix range")
    require(v(delta.p, 2) - v(delta.q, 2) == 9, "two-adic prefix precision")
    require(delta.q == 3 ** v(delta.q, 3), "only original denominator prime")
    Ac, Bc, E = pair_columns(word, n, cols)
    shifted = [flint.fmpq(x) + delta * y for x, y in zip(Ac, Bc)]
    require(all(x.q == 1 for x in shifted), "original 3^E denominator suffices")
    require(
        sum(abs(x) for x in shifted) <= 5 * 3**E, "complete original archimedean bound"
    )
    Ashift = [int(x.p) for x in shifted]
    A, B = sum(x * y for x, y in zip(r, Ashift)), sum(x * y for x, y in zip(r, Bc))
    require(
        A and B and v(A, 3) == v(B, 3),
        "three-integral ratio defeating relaxed first minimum",
    )
    rows = rows_int(n, u, cols, range(1, n + 1))
    K = flint.fmpz_mat(sat_kernel(rows))
    G = K * K.transpose()
    P = K * flint.fmpz_mat([[x, y] for x, y in zip(Ashift, Bc)])
    HH = P.hnf()
    H = flint.fmpz_mat([[HH[i, j] for j in range(2)] for i in range(2)])
    S = (
        flint.fmpq_mat(P.transpose()) * flint.fmpq_mat(G).inv() * flint.fmpq_mat(P)
    ).inv()
    actual, Hr, index, _ = actual_minimum(H, S)
    gram = flint.fmpq_mat(Hr) * S * flint.fmpq_mat(Hr.transpose())
    budget = (2 * n + 1) * bound**2
    require(
        actual <= sum(x * x for x in r) < budget, "short three-integral image exists"
    )
    require(
        gram[1, 1] - gram[0, 1] ** 2 / gram[0, 0] > budget,
        "only first rational line can be paid",
    )
    rho = flint.fmpq(Hr[0, 0], Hr[0, 1])
    require(1 < rho < 2 and rho.q != 1, "line classification repairs relaxed failure")
    repaired = read("line_repair_6.json")
    require(
        rho == flint.fmpq(*map(int, repaired["ratio"])),
        "retained exact exceptional line",
    )
    remaining = F + delta - 1
    previous_C = 0
    failure = None
    for j in range(1, L + 1):
        val = None if not remaining else v(remaining.p, 2) - v(remaining.q, 2)
        base = 3 * j * (j - 1) // 2 + 7 * j
        if val is None or (val - base) % 3:
            failure = (j, val)
            break
        new_C = (val - base) // 3
        if new_C - previous_C not in (0, 1):
            failure = (j, val)
            break
        previous_C = new_C
        remaining -= (
            flint.fmpq(8, 9) ** (j * (j - 1) // 2 + new_C) * flint.fmpq(128, 243) ** j
        )
    require(failure == (2, 9), "relaxed scalar is not a genuine binary prefix")


def controls():
    for p, sign, cycle in ((3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2])):
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            require(
                ((p * a + sign) // 2 if a % 2 else a // 2) == b, "literal control cycle"
            )
    require(2**524 < 5**330, "negative multiplier-five leading consumer margin")
    for n, text, leading in ((5, "1001101000", -3), (8, "0010111010011001", -9)):
        word = list(map(int, text))
        C = [0]
        for bit in word:
            C.append(C[-1] + bit)

        def u(h):
            return h * (h - 1) // 2 + C[n + h] - C[n]

        poly = det_poly([[u(i - k) for k in range(n + 1)] for i in range(n + 1)])
        require(
            int(poly[poly.degree()]) == leading, "nonunit leading coefficient witness"
        )
        if n == 8:
            require(poly.degree() == 114, "leading-nine exact degree")


def head_determinants():
    records = read("head_determinants.json")
    require(
        [r["n"] for r in records] == list(range(2, 9)), "complete determinant orders"
    )
    for record in records:
        n = record["n"]
        counts = Counter()
        worst = None
        first3 = None
        first_odd = None
        for value in range(1 << (2 * n)):
            word = [(value >> i) & 1 for i in range(2 * n)]
            C = [0]
            for bit in word:
                C.append(C[-1] + bit)

            def u(h):
                return h * (h - 1) // 2 + C[n + h] - C[n]

            exponents = [[u(i - k) for k in range(n + 1)] for i in range(n + 1)]
            polynomial = det_poly(exponents)
            require(bool(polynomial), "nonzero consecutive head determinant")
            top = sum(exponents[i][n - i] for i in range(n + 1))
            drop = top - polynomial.degree()
            leading = int(polynomial[polynomial.degree()])
            counts[drop, leading] += 1
            now = dict(n=n, word=word, drop=drop, lc=leading, v3=v(leading, 3))
            if worst is None or drop > worst["drop"]:
                worst = now
            if leading % 3 == 0 and first3 is None:
                first3 = now
            if abs(leading) & (abs(leading) - 1) and first_odd is None:
                first_odd = now
        require(record["cases"] == 1 << (2 * n), "all local words included")
        require(
            [[a, b, c] for (a, b), c in sorted(counts.items())] == record["counts"],
            "full degree-drop and leading-coefficient spectrum",
        )
        require(
            worst == record["worst"]
            and first3 == record["first3"]
            and first_odd == record["first_not_power_two"],
            "exact extremal witnesses",
        )
