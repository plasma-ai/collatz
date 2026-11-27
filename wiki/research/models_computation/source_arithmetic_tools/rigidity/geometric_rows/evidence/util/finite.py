"""Exact internal tests for the finite GE consumer and its limits."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys
import flint
from common import (
    BASE,
    NATIVE,
    det_odd,
    full_pair,
    realized,
    word,
    require,
    word_kernel,
)

UTIL = BASE.parents[1] / "normal_windows/evidence/util"
sys.set_int_max_str_digits(0)


def alpha_gamma(v, w, p, q):
    R = len(v) - 1
    a = sum((x * p**j * q ** (R - j) for j, x in enumerate(v)))
    g = (p - q) * sum(
        (
            v[j] * sum((w[i] * p ** (j - 1 - i) * q ** (R - j + i) for i in range(j)))
            for j in range(R + 1)
        )
    )
    return (a, g)


def ge(v, p, q, k, lower=1):
    R = len(v) - 1
    a = sum((x * p**j * q ** (R - j) for j, x in enumerate(v)))
    pm = max(sum((max(x, 0) for x in v)), sum((max(-x, 0) for x in v)))
    return lower * abs(a) * p**k >= q ** (R + k) * pm


def obstruction():
    p, q, k, R = (2187, 2048, 9, 18)
    w = list(map(int, "000001010000111000111111001"))
    f = [-1, -1, 0, 0, -1, 0, 1, 0, 0, 1]
    y0 = F(141342017679791077014095527936, 50429095204865091494101063253)
    ys = [y0]
    for e in w:
        ys.append((p * ys[-1] + (p - q) * e) / q)
    H = [[w[r + i] for i in range(k)] for r in range(R + 1)]
    require(flint.fmpz_mat(H).rank() == k, "flint.fmpz_mat(H).rank() == k")
    shifts = [[0] * j + f + [0] * (R - j - 9) for j in range(10)]
    require(
        flint.fmpz_mat(shifts).rank() == R + 1 - k,
        "flint.fmpz_mat(shifts).rank() == R + 1 - k",
    )
    for v in shifts:
        require(
            all((sum((v[r] * w[r + i] for r in range(R + 1))) == 0 for i in range(k))),
            "all((sum((v[r] * w[r + i] for r in range(R + 1))) == 0 for i in range(k)))",
        )
        require(
            sum((a * b for a, b in zip(v, ys))) == 0,
            "sum((a * b for a, b in zip(v, ys))) == 0",
        )
    require(
        y0 > 1 and all((y.denominator % 2 and y > 0 for y in ys)),
        "y0 > 1 and all((y.denominator % 2 and y > 0 for y in ys))",
    )
    require(
        not any((ge(v, p, q, k) for v in shifts)),
        "not any((ge(v, p, q, k) for v in shifts))",
    )
    ext = w + [0] * 10
    require(det_odd(ext, 19), "det_odd(ext, 19)")
    row = f + [0] * 9
    require(ge(row, p, q, k, 139), "ge(row, p, q, k, 139)")
    a, g = alpha_gamma(row, w, p, q)
    require(-F(g, a) == y0, "-F(g, a) == y0")
    top = shifts[-1]
    at, gt = alpha_gamma(top, w, p, q)
    require(at % 2 == 1, "at % 2 == 1")
    for S in (1, 3, 139):
        budget = F(q**k * q**R, p**R * (S + 1))
        require(sum(map(abs, top)) <= budget, "sum(map(abs, top)) <= budget")
        require(
            all((s * a + g != 0 for s in range(1, S + 1))),
            "all((s * a + g != 0 for s in range(1, S + 1)))",
        )
    finite = realized(p, q, ext, (139, 2363, 128))
    paid = full_pair(finite, ext, row, p, q, (139, 2363, 128), k)
    require(
        paid["primitive_pair"]
        == [-50429095204865091494101063253, -727137940331532038437097733029],
        "complete primitive positive-source nonvanishing pair",
    )
    require(paid["full_gcd"] == 139 * 2048**9, "full geometric fixture gcd")
    require(
        paid["guaranteed_K_after_refund"] == 205 and paid["actual_v2"] == 304,
        "exact refunded and actual fixture conductors",
    )
    require(
        not paid["raw_price_less_than_floor"], "not paid['raw_price_less_than_floor']"
    )
    beta = F(q, p)
    delta = [
        (1 - beta) * sum((w[i] * beta ** (i - j) for i in range(j, len(w))))
        for j in range(len(w) + 1)
    ]
    xi = y0 + delta[0]
    head = flint.fmpq_mat(H[:k])
    coordinates = head.solve(flint.fmpq_mat([[str(y)] for y in ys[:k]]))
    av = [F(str(coordinates[i, 0])) for i in range(k)]
    require(
        all(
            (sum((F(H[r][i]) * av[i] for i in range(k))) == ys[r] for r in range(R + 1))
        ),
        "all((sum((F(H[r][i]) * av[i] for i in range(k))) == ys[r] for r in range(R + 1)))",
    )
    u = [(av[i] + (1 - beta) * beta**i) / xi for i in range(k)]
    residual = [
        F(p, q) ** r - sum((H[r][i] * u[i] for i in range(k))) for r in range(R + 1)
    ]
    require(
        residual == [beta**k * delta[r + k] / xi for r in range(R + 1)],
        "residual == [beta ** k * delta[r + k] / xi for r in range(R + 1)]",
    )
    dual_upper = max([F(0)] + residual) - min([F(0)] + residual)
    primal_lower = abs(F(a, q**R)) / 3
    require(dual_upper < beta**k, "dual_upper < beta ** k")
    require(primal_lower >= beta**k / 139, "primal_lower >= beta ** k / 139")
    return {
        "word": "".join(map(str, w)),
        "R": R,
        "k": k,
        "whole_kernel_root": str(y0),
        "kernel_dimension": 10,
        "all_rows_fail_GE": True,
        "odd_normal_extension": "".join(map(str, ext)),
        "chart_lower_139_accepts_f": True,
        "finite_native": paid,
        "dual_upper": str(dual_upper),
        "primal_lower": str(primal_lower),
        "binary_threshold": str(beta**k),
        "native_threshold": str(beta**k / 139),
    }


def native_checks():
    records = json.loads((UTIL.parent / "assets/native_rows.json").read_text())
    cache, out = ({}, [])
    for rec in records:
        p, q, k, v = (rec["p"], rec["q"], rec["k"], rec["row"])
        chart = next((ch for pp, qq, ch in NATIVE if (pp, qq) == (p, q)))
        key = (rec["family"], rec["length"], p, q)
        if key not in cache:
            e, _ = word(rec["family"], rec["length"])
            cache[key] = (e, realized(p, q, e, chart))
        e, y = cache[key]
        require(ge(v, p, q, k), "ge(v, p, q, k)")
        paid = full_pair(y, e, v, p, q, chart, k)
        out.append(
            {
                "family": rec["family"],
                "p": p,
                "q": q,
                "R": len(v) - 1,
                "k": k,
                "GE": True,
                "value_v2": paid["actual_v2"],
                "K": paid["guaranteed_K_after_refund"],
                "full_gcd": paid["full_gcd"],
                "source": paid["N"],
            }
        )
    data = json.loads(
        (
            UTIL.parent.parent.parent
            / "useful_rows/evidence/assets/interleaved_word.json"
        ).read_text()
    )
    e = list(map(int, data["word"])) + [1] + [0] * 429
    v = [-1] + [0] * 861
    v[48], v[192], v[288], v[432] = (-1, -1, 1, 1)
    for p, q, ch in NATIVE:
        require(ge(v, p, q, 431), "ge(v, p, q, 431)")
        y = realized(p, q, e, ch)
        paid = full_pair(y, e, v, p, q, ch, 431)
        out.append(
            {
                "family": "interleaved",
                "p": p,
                "q": q,
                "R": 861,
                "k": 431,
                "GE": True,
                "value_v2": paid["actual_v2"],
                "K": paid["guaranteed_K_after_refund"],
                "full_gcd": paid["full_gcd"],
                "source_bits": paid["N"].bit_length(),
            }
        )
    return out


def exactness_tests():
    p, q = (9, 8)
    tested, odd, forward, converse, nonunit, zero_slope = (0, 0, 0, 0, 0, 0)
    for k in (1, 2, 3):
        R = 2 * k
        candidates = [
            v for v in product((-1, 0, 1), repeat=R + 1) if 0 < sum(map(abs, v)) <= 3
        ]
        for w in product((0, 1), repeat=R + k):
            M = q ** (R + k)
            C = sum((w[i] * p ** (R + k - 1 - i) * q**i for i in range(R + k)))
            sstar = -C * pow(p, -R - k, M) % M
            for S in (1, 3, 7, 31):
                budget = F(q ** (R + k), p**R * (S + 1))
                cc = []
                for v in candidates:
                    if sum(map(abs, v)) > budget:
                        continue
                    if any(
                        (sum((v[r] * w[r + i] for r in range(R + 1))) for i in range(k))
                    ):
                        continue
                    a, g = alpha_gamma(v, w, p, q)
                    cc.append((a, g))
                roots = [
                    s for s in range(1, S + 1) if all((s * a + g == 0 for a, g in cc))
                ]
                slopes = [a for a, g in cc if a]
                if not slopes:
                    require(
                        all((g == 0 for a, g in cc)), "all((g == 0 for a, g in cc))"
                    )
                    require(
                        roots == list(range(1, S + 1)), "roots == list(range(1, S + 1))"
                    )
                    zero_slope += 1
                    continue
                valuation = min(((abs(a) & -abs(a)).bit_length() - 1 for a in slopes))
                reduced = M // (1 << valuation)
                require(reduced > S, "reduced > S")
                read = sstar % reduced
                if valuation == 0:
                    odd += 1
                else:
                    nonunit += 1
                require(
                    bool(roots) == (1 <= read <= S), "bool(roots) == (1 <= read <= S)"
                )
                require(not roots or roots == [read], "not roots or roots == [read]")
                for a, g in cc:
                    if 1 <= read <= S:
                        require(read * a + g == 0, "read * a + g == 0")
                        converse += 1
                    for s in roots:
                        require(
                            (s - sstar) % reduced == 0, "(s - sstar) % reduced == 0"
                        )
                        forward += 1
                tested += len(cc)
    return dict(
        selected_cheap_rows=tested,
        odd_classes=odd,
        nonunit_classes=nonunit,
        zero_slope_classes=zero_slope,
        forward_instances=forward,
        converse_instances=converse,
    )


def alphabet_control():
    p, q, k, R, S = (9, 8, 1, 7, 1)
    w = list(range(7, -1, -1))
    ys = list(range(1, 10))
    require(
        all((q * ys[i + 1] == p * ys[i] + w[i] for i in range(8))),
        "all((q * ys[i + 1] == p * ys[i] + w[i] for i in range(8)))",
    )
    v = [0] * 7 + [1]
    a, g = alpha_gamma(v, w, p, q)
    require(
        a % 2 == 1 and sum((v[r] * w[r] for r in range(8))) == 0,
        "a % 2 == 1 and sum((v[r] * w[r] for r in range(8))) == 0",
    )
    wrong_budget = F(q ** (R + k), p**R * (S + 1))
    right_budget = F(q ** (R + k), p**R * (S + 7))
    require(wrong_budget > 1 > right_budget, "wrong_budget > 1 > right_budget")
    require(
        sum((v[r] * ys[r] for r in range(8))) == q**k,
        "sum((v[r] * ys[r] for r in range(8))) == q ** k",
    )
    require(S * a + g != 0, "S * a + g != 0")
    return dict(
        word=w,
        states=ys,
        row=v,
        phi=8,
        alpha=a,
        gamma=g,
        wrong_binary_budget=str(wrong_budget),
        right_budget=str(right_budget),
    )


def inhabited_exactness():
    """Exercise the binary converse nonvacuously on the q=2 control."""
    kernel = word_kernel
    p, q = (3, 2)
    ys, e = ([1], [])
    for _ in range(150):
        digit = ys[-1] % 2
        e.append(digit)
        ys.append((3 * ys[-1] + digit) // 2)
    found = []
    for k in (8, 12, 16, 24, 32, 48):
        for extra in (1, 2, 4):
            R = k + extra
            budget = F(q ** (R + k), 2 * p**R)
            cc = [v for v in kernel(e, R, k) if sum(map(abs, v)) <= budget]
            for v in cc:
                a, g = alpha_gamma(v, e, p, q)
                require(a + g == 0, "a + g == 0")
            odd = sum((alpha_gamma(v, e, p, q)[0] % 2 for v in cc))
            if odd:
                found.append(dict(R=R, k=k, cheap=len(cc), odd=odd))
    require(found, "found")
    return found


def nonunit_exactness():
    kernel = word_kernel
    from math import gcd

    p, q, R, k = (3, 2, 17, 16)
    ys, e = ([1], [])
    for _ in range(R + k):
        digit = ys[-1] % 2
        e.append(digit)
        ys.append((p * ys[-1] + digit) // q)
    e[-1] ^= 1
    require((p * ys[-2] + e[-1]) % q == 1, "(p * ys[-2] + e[-1]) % q == 1")
    data = json.loads((BASE / "assets/nonunit_reading.json").read_text())
    require(
        data["word"] == "".join(map(str, e)), "data['word'] == ''.join(map(str, e))"
    )
    B = data["basis"]
    from common import rows, kernel as matrix_kernel

    actual = matrix_kernel([[e[j + i] for i in range(k)] for j in range(R + 1)])
    require(
        flint.fmpz_mat(B).hnf() == actual.hnf(),
        "flint.fmpz_mat(B).hnf() == actual.hnf()",
    )
    budget = F(q ** (R + k), 2 * p**R)
    require(
        len(B) == 3 and sorted((sum(map(abs, v)) for v in B)) == [10, 10, 12],
        "len(B) == 3 and sorted((sum(map(abs, v)) for v in B)) == [10, 10, 12]",
    )
    require(
        all((sum(map(abs, v)) <= budget for v in B)),
        "all((sum(map(abs, v)) <= budget for v in B))",
    )
    require(
        all((sum((v[j] * ys[j] for j in range(R + 1))) == 0 for v in B)),
        "all((sum((v[j] * ys[j] for j in range(R + 1))) == 0 for v in B))",
    )
    slopes = [alpha_gamma(v, e, p, q)[0] for v in B]
    require(gcd(*slopes) == 2, "gcd(*slopes) == 2")
    M = q ** (R + k)
    C = sum((e[i] * p ** (R + k - 1 - i) * q**i for i in range(R + k)))
    sstar = -C * pow(p, -R - k, M) % M
    require(
        sstar == 2**32 + 1 and sstar % (M // 2) == 1,
        "sstar == 2 ** 32 + 1 and sstar % (M // 2) == 1",
    )
    return dict(
        p=p,
        q=q,
        R=R,
        k=k,
        word="".join(map(str, e)),
        unchanged_states_through_R=ys[: R + 1],
        basis=B,
        budget=str(budget),
        prefix_residue=sstar,
        alpha_gcd=2,
        modified_word_not_realized_at_final_endpoint=True,
        final_modified_numerator=p * ys[-2] + e[-1],
    )
