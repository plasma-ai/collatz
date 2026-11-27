"""Exact first tests for next-defect selection and integral triangular lifting."""

import json
import math
import random
from fractions import Fraction
from pathlib import Path
from flint import fmpz_mat
from .common import Tape, deposits, seed_mod, rank_mod, need, valuation, P, Q, R


def exact_record(bits, m, n, g, seed=None):
    gam, t = (g[:-1], g[-1])
    f = t - 9 * sum(gam)
    need(len(bits) >= m + n + 1, "next column retained")
    need(
        all((sum((c * bits[i + s] for i, c in enumerate(gam))) == t for s in range(m))),
        "constant columns",
    )
    delta = sum((c * bits[i + m] for i, c in enumerate(gam))) - t
    D = deposits([-9 + b for b in bits], P, Q, n)
    A = R * sum((c * P**i * Q ** (n - i) for i, c in enumerate(gam)))
    B = R * sum((c * D[i] * Q ** (n - i) for i, c in enumerate(gam))) + f * Q**n
    Wnum = (
        R * sum((abs(c) * P**i * Q ** (n - i) for i, c in enumerate(gam)))
        + abs(f) * Q**n
    )
    if seed is None:
        seed = seed_mod([-9 + b for b in bits], P, Q, m + n + 1)
        if not seed:
            seed = Q ** (m + n + 1)
    vs = [seed]
    for b in bits[: m + n + 1]:
        nxt = P * vs[-1] - 9 + b
        need(nxt % Q == 0, "same finite integral realizer")
        vs.append(nxt // Q)
    N = R * sum((c * vs[i] for i, c in enumerate(gam))) + f
    need(A * seed + B == Q**n * N, "complete pullback")
    need(N % Q**m == 0, "realized precision")
    if delta % Q:
        need(valuation(N) == 7 * m + valuation(delta), "exact next-defect valuation")
    if f % 5 or f % 23:
        need(N != 0, "integer-coset selector")
    content = math.gcd(A, B)
    need(content > 0, "selected image nontrivial")
    even = valuation(content)
    raw_precision = 7 * (m + n)
    if delta % Q:
        raw_precision += valuation(delta)
    aa, bb = (A // content, B // content)
    height = abs(aa) + abs(bb)
    return dict(
        g=g,
        f=f,
        delta=delta,
        l1=sum(map(abs, gam)),
        W_numerator=Wnum,
        W_denominator=Q**n,
        W_bits=math.log2(Wnum) - 7 * n,
        A=A,
        B=B,
        content=content,
        primitive_A=aa,
        primitive_B=bb,
        even_content=even,
        raw_precision=raw_precision,
        primitive_precision=max(0, raw_precision - even),
        primitive_surplus=max(0, raw_precision - even) - math.log2(height),
        value_nonzero=N != 0,
        seed=seed,
        seed_bits=seed.bit_length(),
        primitive_integer_root=aa != 0 and -bb % aa == 0,
    )


def selectors():
    rng = random.Random(4357)
    random_bits = [rng.randrange(2) for _ in range(520)]
    tm = [j.bit_count() % 2 for j in range(520)]

    def de_bruijn(k):
        a, word = ([0] * (2 * k), [])

        def db(t, p):
            if t > k:
                if k % p == 0:
                    word.extend(a[1 : p + 1])
            else:
                a[t] = a[t - p]
                db(t + 1, p)
                for j in range(a[t - p] + 1, 2):
                    a[t] = j
                    db(t + 1, t)

        db(1, 1)
        return word

    db = de_bruijn(10)
    datasets = [
        ("random", random_bits, None),
        ("thue_morse", tm, None),
        ("de_bruijn_10", db, None),
    ]
    for offset in (0, -9):
        v, digits = (4, [])
        for _ in range(520):
            eps = (-P * v - offset) % Q
            digits.append(eps + offset + 9)
            v = (P * v + offset + eps) // Q
        datasets.append(("full_digit_offset_" + str(offset), digits, 4))
    result = []
    for name, bits, seed in datasets:
        for target in (16, 32, 64, 128):
            m = next(
                (
                    h
                    for h in range(target, target + 16)
                    if rank_mod(
                        [[bits[i + j] for j in range(h + 1)] for i in range(h + 1)], 2
                    )
                    == h + 1
                ),
                None,
            )
            if m is None:
                result.append(dict(name=name, target=target, normal_order_found=False))
                continue
            n = (3 * m + 1) // 2
            out = Tape(bits, e0=-9, delta=1).analyze(m, n, seed=seed)
            choices = {}
            for label, predicate in (
                (
                    "odd_next",
                    lambda g: (
                        (sum((c * bits[i + m] for i, c in enumerate(g[:-1]))) - g[-1])
                        % 2
                    ),
                ),
                (
                    "next_mod128",
                    lambda g: (
                        (sum((c * bits[i + m] for i, c in enumerate(g[:-1]))) - g[-1])
                        % Q
                    ),
                ),
                ("coset_mod115", lambda g: (g[-1] - 9 * sum(g[:-1])) % R),
            ):
                candidates = [d for d in out["_recs"] if predicate(d["g"])]
                need(candidates, "selected basis covers the normal class")
                g = min(candidates, key=lambda d: d["W"])["g"]
                choices[label] = exact_record(bits, m, n, g, seed)
            row = dict(
                name=name,
                target=target,
                m=m,
                n=n,
                normal_order_found=True,
                bits=bits[: m + n + 1],
                distinct_windows=len(
                    set((tuple(bits[i : i + m]) for i in range(n + 1)))
                ),
                choices=choices,
            )
            result.append(row)
    return result


def triangular():
    rng = random.Random(4358)
    result = []
    for m in (16, 32, 64, 128):
        d, n = (m, 3 * m // 2)
        k = n - d + 1
        short = m - k
        period = [rng.randrange(2) for _ in range(d)]
        bits = [period[j % d] for j in range(m + n + 1)]
        J = m + d - 1
        bits[J] ^= 1
        for j in range(J + 1, len(bits)):
            bits[j] = rng.randrange(2)
        pivot = bits[J] - bits[J - d]
        need(abs(pivot) == 1, "unit first defect")
        D = [[bits[d + j + s] - bits[j + s] for j in range(k)] for s in range(m)]
        need(
            all((D[s][j] == 0 for s in range(short) for j in range(k))),
            "initial zero block",
        )
        triangular_det = int(fmpz_mat(D[short:]).det())
        need(abs(triangular_det) == 1, "unimodular defect block")
        base = Tape(bits, e0=-9, delta=1).analyze(short, d - 1)
        lifts = []
        for rec in base["_recs"]:
            g, t = (rec["g"][:-1], rec["g"][-1])
            rhs = [
                sum((c * bits[i + s] for i, c in enumerate(g))) - t for s in range(m)
            ]
            b = [0] * k
            for s in range(short, m):
                j = m - 1 - s
                known = sum((b[h] * D[s][h] for h in range(j + 1, k)))
                need(D[s][j] == pivot, "triangular diagonal")
                b[j] = -(rhs[s] + known) // pivot
            gam = g + [0] * (n + 1 - d)
            for j, c in enumerate(b):
                gam[j] -= c
                gam[d + j] += c
            need(
                all(
                    (
                        sum((c * bits[i + s] for i, c in enumerate(gam))) == t
                        for s in range(m)
                    )
                ),
                "integral lifted relation",
            )
            need(sum(gam) == sum(g), "coset functional preserved")
            Hb = sum(map(abs, g))
            need(
                all((abs(b[j]) <= 2 ** (k - 1 - j) * Hb for j in range(k))),
                "coefficient geometric bound",
            )
            rr = Fraction(P, Q)
            weighted_b = sum((abs(b[j]) * rr**j for j in range(k)))
            bound = Hb * (2**k - rr**k) / (2 - rr)
            need(weighted_b <= bound, "exact weighted lift bound")
            if (t - 9 * sum(g)) % R:
                lifts.append(exact_record(bits, m, n, gam + [t]))
        need(lifts, "reduced coset escape exists in fixture")
        best = min(lifts, key=lambda x: Fraction(x["W_numerator"], x["W_denominator"]))
        repeat_length = next((j for j in range(m) if bits[j] != bits[d + j]))
        need(repeat_length == m - 1, "shorter repetition was not removed")
        row = dict(
            m=m,
            n=n,
            d=d,
            k=k,
            short=short,
            pivot=pivot,
            period=period,
            bits=bits,
            triangular_det=triangular_det,
            repeat_length=repeat_length,
            repetition_raw_margin=7 * repeat_length - d * math.log2(P / Q),
            chosen_lift=best,
        )
        result.append(row)
    return result


def odd_pivot_control():
    result = []
    for D, k in ((3, 4), (129, 8), (257, 16)):
        bits = [0] * (2 * k + 3)
        bits[k + 1] = 1
        defects = [bits[s] + D * bits[s + 1] for s in range(2 * k + 1)]
        need(
            defects[:k] == [0] * k and defects[k : k + 2] == [D, 1],
            "binary first-defect realization",
        )
        mat = [[defects[s + k - j] for j in range(k)] for s in range(k)]
        need(
            mat
            == [
                [D if i == j else 1 if i == j + 1 else 0 for j in range(k)]
                for i in range(k)
            ],
            "bidiagonal shifted-defect matrix",
        )
        sol = [Fraction((-1) ** j, D ** (j + 1)) for j in range(k)]
        need(
            all(
                (
                    sum((mat[i][j] * sol[j] for j in range(k))) == (1 if i == 0 else 0)
                    for i in range(k)
                )
            ),
            "exact rational inverse column",
        )
        c = math.lcm(*(z.denominator for z in sol))
        need(c == D**k and rank_mod(mat, 2) == k, "odd unit is not an integer unit")
        result.append(
            dict(
                D=D,
                k=k,
                bits=bits,
                annihilator=[1, D],
                exact_target_multiplier=c,
                multiplier_bits=math.log2(c),
            )
        )
    return result


def retained_zero_control():
    data = json.loads(
        (Path(__file__).resolve().parents[1] / "assets/zero_line.json").read_text()
    )
    gam, t, seed = (data["gamma"], data["t"], data["v0"])
    v, bits = (seed, [])
    for _ in range(19):
        b = (9 - P * v) % Q
        bits.append(b)
        v = (P * v - 9 + b) // Q
    need(bits[:18] == [int(c) for c in "111100000010110001"], "retained binary prefix")
    need(
        data["binary_prefix"] == "".join(map(str, bits[:18])),
        "retained word agrees with witness",
    )
    x, v = 36 * seed - 5, seed
    for bit in bits[:18]:
        for depth in (3, 2) if bit == 0 else (2, 3):
            for parity in [1] * depth + [0]:
                need(x % 2 == parity, "literal paired shortcut branch")
                x = (3 * x + 1) // 2 if parity else x // 2
        v = (P * v - 9 + bit) // Q
        need(x == 36 * v - 5, "literal paired coordinate")
    rec = exact_record(bits, 6, 12, gam + [t], seed)
    need(
        not rec["value_nonzero"] and rec["f"] % R == 0 and (rec["delta"] % Q == 0),
        "both selectors reject retained zero line",
    )
    need((rec["A"], rec["B"]) == (115, -115 * seed), "complete legal zero-line image")
    need(
        sum(c * P**i * Q ** (12 - i) for i, c in enumerate(gam)) == 1,
        "nonzero unit source coefficient",
    )
    need(
        rec["l1"] == 251299856273 and 2 * rec["l1"] < Q**6,
        "short zero-line coefficients",
    )
    need(
        len({tuple(bits[i : i + 6]) for i in range(13)}) == 13,
        "distinct zero-line windows",
    )
    return dict(bits=bits, record=rec, extension_is_binary=bits[-1] in (0, 1))
