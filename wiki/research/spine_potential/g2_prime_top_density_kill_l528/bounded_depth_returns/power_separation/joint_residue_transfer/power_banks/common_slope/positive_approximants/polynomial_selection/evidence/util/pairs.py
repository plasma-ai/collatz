"""First tests of a coefficient-sensitive two-approximant sign criterion.

Every prefix in a code row is certified at ONE fixed ordinary power exponent.
No claim that these finite sources supply an infinite word is made.
"""

from itertools import combinations
from math import log2

from flint import fmpz_mat

from .boundary import data, evaluated, kernel, require, source_mod, vp


def least_source(word):
    t, o, E = data(word + (2,))
    xi = -E * pow(3**o, -1, 2**t) % 2**t
    target = (22 * xi + 7) * pow(7, -1, 2 ** (t + 1)) % 2 ** (t + 1)
    j = 0
    for bit in range(t - 2):
        mod = 2 ** (bit + 4)
        if pow(9, j, mod) != target % mod:
            j += 2**bit
        require(pow(9, j, mod) == target % mod, "original exponent lift")
    period = 2 ** (t - 1)
    N = 2 * j + period * ((5 - 2 * j) * pow(period, -1, 15) % 15)
    if N < 20:
        N += 15 * period
    require(N % 30 == 20 and vp(N) in (1, 2), "source progression")
    return N


def certify_source(N, word):
    for i, d in enumerate(word):
        S, O, E = data(word[:i])
        require(vp(source_mod(N, S, O, E, 256)) == d, "same-source literal departure")
    S, O, E = data(word)
    require(source_mod(N, S, O, E, 16) in (4, 8, 12), "same-source terminal depth")


def tests(code, m, d, a, b):
    code = code[:m]
    rows = kernel(code, d)
    L = fmpz_mat(rows).lll()
    rows = [[int(L[i, j]) for j in range(L.ncols())] for i in range(L.nrows())]
    Fnum = sum(code[j] * b**j * a ** (m - 1 - j) for j in range(m))
    vals = []
    for row in rows:
        p, q = evaluated(row, d, a, b)
        A, B = row[: d + 1], row[d + 1 :]
        require(
            all(
                sum(B[j] * code[k - j] for j in range(d + 1) if 0 <= k - j < m) == 0
                for k in range(d + 1, m)
            ),
            "formal matched order",
        )
        C = max(sum(map(abs, A)), sum(map(abs, B)))
        if q < 0:
            p, q = -p, -q
        vals.append(
            {
                "p": p,
                "q": q,
                "B_l1": sum(map(abs, B)),
                "C_l1": C,
                "positive": p >= 0 and q > 0,
                "row": row,
            }
        )
    pairs = []
    for i, j in combinations(range(len(vals)), 2):
        v, w = vals[i], vals[j]
        det = v["p"] * w["q"] - w["p"] * v["q"]
        if not det:
            continue
        require(det % b**m == 0, "polynomial determinant divisibility")
        left = v["B_l1"] * w["B_l1"] * b**m * a ** (2 * d + 1 - m)
        right = (a - b) ** 2 * Fnum
        passed = left < right
        require(not passed or v["positive"] or w["positive"], "proved sign criterion")
        pairs.append((v["B_l1"] * w["B_l1"], i, j, passed, left, right))
    best = min(pairs) if pairs else None
    positives = [
        (m * log2(b) - d * log2(a) - log2(v["C_l1"]), i)
        for i, v in enumerate(vals)
        if v["positive"]
    ]
    out = {
        "m": m,
        "d": d,
        "dimension": len(rows),
        "image_rank_at_least_two": bool(pairs),
        "zero_eval_rows": sum(v["p"] == v["q"] == 0 for v in vals),
        "positive_rows": len(positives),
        "pair_criterion": bool(best and best[3]),
        "coefficient_gain_lower": max(positives)[0] if positives else None,
    }
    if best:
        out["best_pair"] = {
            "indices": best[1:3],
            "B_l1_product": best[0],
            "margin_bits": log2(best[5]) - log2(best[4]),
            "left": best[4],
            "right": best[5],
        }
        out["witness_rows"] = [vals[i] for i in best[1:3]]
    elif positives:
        out["witness_rows"] = [vals[max(positives)[1]]]
    return out


def code_lcg(seed, n):
    result = []
    for _ in range(n):
        seed = (1664525 * seed + 1013904223) % 2**32
        result.append(seed >> 31)
    return tuple(result)


def main():
    alphabets = [((2, 3), (3, 2)), ((2, 2, 3), (2, 3, 2)), ((2, 3, 3), (3, 2, 3))]
    codes = [
        ("negative_repair_repeat", tuple(map(int, ("000101100" * 15)[:128]))),
        ("Thue_Morse", tuple(i.bit_count() % 2 for i in range(128))),
    ]
    codes += [(f"lcg_{s}", code_lcg(s, 128)) for s in (1, 17, 2026, 314159)]
    out = []
    for u, v in alphabets:
        t, o, _ = data(u)
        a, b = 3**o, 2**t
        for name, code in codes:
            word = sum((u if bit else v for bit in code), ())
            N = least_source(word)
            certify_source(N, word)
            results = []
            for m in (16, 32, 64, 96, 128):
                d = (54 * m + 99) // 100
                result = tests(code, m, d, a, b)
                _, _, Eu = data(u)
                _, _, Ev = data(v)
                Delta = Eu - Ev
                Q = a - b
                M = Q * Delta
                delta = vp(Delta)
                tested = 0
                for witness in result.get("witness_rows", []):
                    p, q = witness["p"], witness["q"]
                    if not witness["positive"]:
                        continue
                    precision = t * m + min(vp(q), delta)
                    zmod = source_mod(N, 0, 0, 0, 2**precision)
                    I = (a * (Q * zmod + Ev) * q + M * p) % 2**precision
                    require(
                        I == 0, "paid positive certificate at unchanged original power"
                    )
                    # A_0+M exceeds z_0>2^N for these N.  Every reported
                    # finite gain is smaller than this unchanged source price.
                    require(
                        t * m < N, "finite gain remains below original source price"
                    )
                    tested += 1
                require(tested > 0, "positive selected witness at every cut")
                result["original_source_certificate_checks"] = tested
                results.append(result)
            out.append(
                {
                    "alphabet": [u, v],
                    "name": name,
                    "code": "".join(map(str, code)),
                    "fixed_N": N,
                    "literal_blocks": len(word),
                    "rows": results,
                }
            )
    # The proposed sign statement is arithmetic and also uses the literal
    # quinary alphabet; this test never asserts arbitrary quinary exclusion.
    quinary = [tests(tuple(map(int, "000101100")), 9, 5, 5**5, 2**7)]
    return {"fixed_sources": out, "quinary": quinary}
