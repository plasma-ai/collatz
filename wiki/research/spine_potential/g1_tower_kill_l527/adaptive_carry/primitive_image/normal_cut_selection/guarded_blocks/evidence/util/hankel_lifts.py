"""Pull coefficient-dependent Hankel null vectors to the full original image."""

from bootstrap import OUT, _require, cs
from guarded_transport import v2
from fractions import Fraction as F
from math import gcd, log2
from flint import fmpz_mat
import json


def run():
    cases = json.loads((OUT / "hankel.json").read_text())
    words = dict(
        tm=[v for d in cs.forms.depths("tm", 500) for v in [1] * d + [0]],
        burst=cs.burst_word(300),
    )
    results = []
    for r in cases:
        if not r.get("generic_same_support_nonzero"):
            continue
        s, w = (r["start"], r["size"])
        n, N = (s + w - 2, s + 2 * w - 1)
        word = words[r["word"]]
        f = cs.word_coefficients(word, N + 1)
        A = fmpz_mat([[f.get(s + i + j, 0) for j in range(w)] for i in range(w)])
        U, dim = A.nullspace()
        _require(
            dim == w - r["actual_rank"] and A * U == fmpz_mat(w, w),
            "dim == w - r['actual_rank'] and A * U == fmpz_mat(w, w)",
        )
        C = []
        current = 0
        for j in range(n + 1):
            current = 3 * current + (f.get(j, 0) << j)
            C.append(current)
        weights = [2**i * 3 ** (n - i) for i in range(w)]
        prec = 4 * N + 512
        _require(len(word) >= prec, "len(word) >= prec")
        rho = cs.word_source(word, prec)
        rows = []
        images = []
        unit_rows = []
        fixed_image = None
        fixed_valuation = None
        for k in range(dim):
            P = [int(U[w - 1 - i, k]) for i in range(w)]
            g = gcd(*P)
            P = [v // g for v in P]
            _require(
                all(
                    (
                        sum((P[i] * f.get(j - i, 0) for i in range(w))) == 0
                        for j in range(n + 1, N)
                    )
                ),
                "all((sum((P[i] * f.get(j - i, 0) for i in range(w))) == 0 for j in range(n + 1, N)))",
            )
            a = sum((p * wi for p, wi in zip(P, weights)))
            b = a + sum(((p << i) * C[n - i] for i, p in enumerate(P)))
            if a == b == 0:
                rows.append(dict(zero_image=True))
                continue
            g = gcd(a, b)
            a //= g
            b //= g
            if fixed_image is None:
                fixed_image = (a, b)
            if (a, b) == fixed_image:
                unit_rows.append([F(p, g) for p in P])
            elif (-a, -b) == fixed_image:
                unit_rows.append([F(-p, g) for p in P])
            cost = sum((abs(p) * wi for p, wi in zip(P, weights)))
            value = (a * rho + b) % (1 << prec)
            _require(value, "value")
            if fixed_valuation is None:
                fixed_valuation = v2(value)
            images.append([a, b])
            rows.append(
                dict(
                    zero_image=False,
                    valuation=v2(value),
                    content_bits=g.bit_length(),
                    gain_bits=v2(value) - log2(cost) + log2(g),
                    root_positive=a * b < 0,
                    pair_hex=[hex(a), hex(b)],
                    polynomial=P,
                )
            )
        rec = dict(
            word=r["word"],
            anchor=r["anchor"],
            s=s,
            w=w,
            n=n,
            N=N,
            nullity=dim,
            image_rank=int(fmpz_mat(images).rank()) if images else 0,
            rows=rows,
        )
        if rec["image_rank"] == 1 and len(unit_rows) == dim:

            def cost(U):
                return sum((abs(p) * wi for p, wi in zip(U, weights)))

            signs = []
            compatible = True
            for j in range(w):
                ss = {(U[j] > 0) - (U[j] < 0) for U in unit_rows if U[j]}
                if len(ss) > 1:
                    compatible = False
                signs.append(next(iter(ss)) if ss else 0)
            h = cost(unit_rows[0])
            if compatible and all(
                (
                    sum((si * wi * p for si, wi, p in zip(signs, weights, U))) == h
                    for U in unit_rows
                )
            ):
                certificate = "common_sign_dual"
            elif dim == 2:
                U = unit_rows[0]
                V = [b - a for a, b in zip(*unit_rows)]
                breaks = sorted(
                    ((-a / v, abs(v) * wi) for a, v, wi in zip(U, V, weights) if v)
                )
                total = sum((wi for t, wi in breaks))
                cum = F(0)
                for t, wi in breaks:
                    cum += wi
                    if 2 * cum >= total:
                        break
                h = cost([a + t * v for a, v in zip(U, V)])
                certificate = "exact_weighted_median:" + str(t)
            else:
                raise AssertionError("uncertified higher-dimensional fibre")
            rec["full_span_quotient"] = dict(
                certificate=certificate,
                cost_hex=[hex(h.numerator), hex(h.denominator)],
                gain_bits=fixed_valuation - log2(h.numerator) + log2(h.denominator),
            )
        results.append(rec)
        print(
            {k: v for k, v in rec.items() if k != "rows"},
            "basis_gains",
            [round(x["gain_bits"], 6) for x in rows if not x["zero_image"]],
            "zero_images",
            sum((x["zero_image"] for x in rows)),
            flush=True,
        )
    (OUT / "hankel_lifts.json").write_text(json.dumps(results, indent=2) + "\n")
