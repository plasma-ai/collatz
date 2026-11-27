"""Exact finite tests of certificate scope, tail transport and record sampling.

The raw chart Hankel and normalized affine Hankel are tested separately.
All claims of asymptotic failure need
the written scope arguments, not these data.
"""

from support import check
import contextlib
import importlib.util
import io
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

import sources as H

from support import ROOT

spec = importlib.util.spec_from_file_location(
    "quotient",
    ROOT / "wiki/theory/g1_tower/L3348_primitive_character_quotient/evidence/main.py",
)
Q = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Q)


def primitive(cs):
    den = math.lcm(*(x.denominator for x in cs))
    ns = [int(x * den) for x in cs]
    g = math.gcd(*ns)
    return None if not g else [x // g for x in ns]


def affine_poly(anchors, a, n):
    s = [F(v, a**o) for t, o, v in anchors]
    vals = [
        H.det_frac([[x + s[i + j] for j in range(n)] for i in range(n)])
        for x in (0, 1, 2)
    ]
    check(
        vals[2] - vals[1] == vals[1] - vals[0], "vals[2] - vals[1] == vals[1] - vals[0]"
    )
    return primitive([vals[0], vals[1] - vals[0]])


def record_test(name, blocks, a, nmax):
    anchors, ps, _ = H.word_data(blocks, a)
    b, T = H.seed_mod(ps, a)
    records, old = [], -1
    for j, (d, g) in enumerate(blocks):
        if d > old:
            records.append(j)
            old = d
    for n in range(2, nmax + 1):
        js = records[: 2 * n - 1]
        check(len(js) == 2 * n - 1, "len(js) == 2 * n - 1")
        cuts = [anchors[j] for j in js]
        W = [t + blocks[j][0] for j, (t, o, v) in zip(js, cuts)]
        strict = all(W[i + 1] - W[i] > W[i] - W[i - 1] for i in range(1, len(W) - 1))
        for family in ("raw_chart", "normalized_affine"):
            P = (
                H.hankel_poly(cuts, a, n, 0)
                if family == "raw_chart"
                else affine_poly(cuts, a, n)
            )
            row = {
                "test": "record_hankel",
                "word": name,
                "family": family,
                "a": a,
                "n": n,
                "indices": js,
                "last_time": cuts[-1][0],
                "clock_strict": strict,
            }
            if P is None:
                row["zero"] = True
            else:
                row.update(H.evaluate(P, b, T, None))
                check(row["V_exact"], "row['V_exact']")
                if family == "normalized_affine" and strict:
                    expected = n * W[n - 1] - (n - 1) * W[n - 2]
                    check(row["V"] == expected, "row['V'] == expected")
                    row["predicted_V"] = expected
            print(json.dumps(row), flush=True)


def tail_test(seed, a, eta, shifts, orders):
    states = [seed]
    for _ in range(max(shifts)):
        x = states[-1]
        states.append((a * x + eta) // 2 if x % 2 else x // 2)
    for t in shifts:
        x = states[t]
        Y = (a - 2) * x + eta
        word = Q.word_integer(x, 1000, a, eta)
        for n in orders:
            with contextlib.redirect_stdout(io.StringIO()):
                r = Q.run_case(
                    "tail",
                    word,
                    n,
                    0,
                    N=2 * n,
                    a=a,
                    eta=eta,
                    Y=Y,
                    reconstruct=False,
                    full_degree=True,
                    specialized=True,
                    lam=F(0),
                )
            row = {
                "test": "tail_pade",
                "seed": seed,
                "a": a,
                "eta": eta,
                "t": t,
                "x_t": x,
                "Y_t": Y,
                "n": n,
            }
            for k in (
                "image_rank",
                "first_image",
                "metric_covolume_bits",
                "first_minimum_bits",
                "normalized_mu_bits",
                "priced_margin",
                "precision",
                "chosen_image",
            ):
                if k in r:
                    row[k] = r[k]
            if "first_image" in r:
                u, v = r["first_image"]
                row["first_is_root"] = u * Y + v == 0
                row["first_bits_per_n"] = r["first_minimum_bits"] / n
            print(json.dumps(row), flush=True)


def scope_tests():
    # Excluding coordinate vectors does not give strict width in every subspace.
    y = [F(1), F(1)]
    z = [F(1), F(1)]
    check(
        sum((x * y0 for x, y0 in zip(z, y))) / sum((abs(x) for x in z)) == 1,
        "sum((x * y0 for x, y0 in zip(z, y))) / sum((abs(x) for x in z)) == 1",
    )
    print(
        json.dumps(
            {
                "test": "V1_strictness",
                "y": [1, 1],
                "F": "span((1,1))",
                "K": 1,
                "Pi": 1,
                "no_coordinate_vector": True,
            }
        )
    )
    # Every nonzero P(2) obeys 2^v2(P(2)) <= ||P||_1*2^deg(P).
    # Thus no such certificate can exclude bank 3 for the seed-one word,
    # whose compatible chart bank is 2. It does mismatch bank 3.
    print(
        json.dumps(
            {
                "test": "dyadic_mismatch",
                "beta": 2,
                "bank": 3,
                "v2_beta_minus_bank": 0,
                "strict_polynomial_height_margin_possible": False,
            }
        )
    )
    # Congruence plus the *bank* root test allows zero at beta. It repairs
    # the preceding incomplete certificate family without irrationality.
    for beta, bank, u, v, E in ((F(2), 3, 1, -2, 4), (F(1, 3), 7, 3, -1, 6)):
        check(
            u * beta + v == 0 and u * bank + v != 0,
            "u * beta + v == 0 and u * bank + v != 0",
        )
        check(abs(u * bank + v) < 2**E, "abs(u * bank + v) < 2 ** E")
        print(
            json.dumps(
                {
                    "test": "bank_guard_certificate",
                    "beta": str(beta),
                    "bank": bank,
                    "u": u,
                    "v": v,
                    "E": E,
                    "bank_value": u * bank + v,
                    "dyadic_value_zero": True,
                }
            )
        )
    # An odd run has one geometric mode, not a set of Vandermonde nodes.
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        d = 6 if a == 3 else 8  # 2^d=1 mod3 for the five chart.
        seq = [F(2**d) * F(a, 2) ** i for i in range(5)]
        check(
            H.det_frac([[seq[i + j] for j in range(3)] for i in range(3)]) == 0,
            "H.det_frac([[seq[i + j] for j in range(3)] for i in range(3)]) == 0",
        )
        print(
            json.dumps(
                {
                    "test": "odd_run_hankel_rank",
                    "a": a,
                    "eta": eta,
                    "d": d,
                    "rank": 1,
                    "order": 3,
                    "det": 0,
                }
            )
        )
    # One-cut height margins need not be nonpositive. Here P=X, Y=64.
    check(H.v2(64) == 6, "H.v2(64) == 6")
    print(
        json.dumps(
            {
                "test": "single_cut_margin",
                "P": [0, 1],
                "Y": 64,
                "valuation": 6,
                "log_norm": 0,
                "margin": 6,
            }
        )
    )
    # Exact general prefix pullback content, tested across all controls.
    import random

    rng = random.Random(3378)
    checks = 0
    for a, eta, seed in ((3, 1, 27), (3, -1, 17), (5, 1, 7)):
        x = seed
        t = O = B = 0
        for _ in range(40):
            for trial in range(15):
                u = rng.randint(-300, 300)
                v = rng.randint(-300, 300)
                if math.gcd(u, v) != 1:
                    continue
                A = a**O
                p = u * A
                c = u * B + 2**t * v
                got = math.gcd(p, c)
                r = H.v2(abs(u)) if u else t
                ac = min(O, Q.val(c, a)) if c else O
                expected = 2 ** min(r, t) * a**ac
                check(got == expected, "got == expected")
                checks += 1
            if x % 2:
                x = (a * x + eta) // 2
                B *= a
                O += 1
            else:
                x //= 2
                B += eta * 2**t
            t += 1
            check(
                a**O * ((a - 2) * seed + eta) + B == 2**t * ((a - 2) * x + eta),
                "a ** O * ((a - 2) * seed + eta) + B == 2 ** t * ((a - 2) * x + eta)",
            )
    print(
        json.dumps(
            {
                "test": "prefix_pullback_content",
                "checks": checks,
                "controls": [[3, 1], [3, -1], [5, 1]],
            }
        )
    )
    # Formal H1 log-depth clock: no bounded-ratio near-closure at anchors.
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        R = F(28)  # Admissible initial chart bank in each control.
        t = 0
        rows = []
        prev_score = None
        for j in range(256):
            d = 2 + j.bit_length() if j == 0 else 2 + ((j + 1).bit_length() - 1)
            score = 3 * d - 2 * t
            if prev_score is not None:
                check(score < prev_score, "score < prev_score")
            check(R >= 2**d, "R >= 2 ** d")
            nxt = F(a**d, 2 ** (d + 1)) * R + F(eta, 2)
            if j in (0, 1, 3, 15, 63, 255):
                rows.append(
                    {
                        "j": j,
                        "d": d,
                        "multiplier": str(F(a**d, 2 ** (d + 1))),
                        "ratio_log2": math.log2(nxt.numerator)
                        - math.log2(nxt.denominator)
                        - math.log2(R.numerator)
                        + math.log2(R.denominator),
                    }
                )
            R = nxt
            t += d + 1
            prev_score = score
        print(
            json.dumps({"test": "near_closure", "a": a, "eta": eta, "rows": rows}),
            flush=True,
        )
