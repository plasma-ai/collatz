#!/usr/bin/env python3
"""Exact certificate for the four-case finite frame rule at j=8.

What is proved by this finite checker
-------------------------------------
* the depth-m determinant at (r,j)=(6,8), its W2S m=2 anchor, and
  gcd(D_6,D_8)=1;
* the sign-uniform endpoint inequalities for the four selector cases,
  reduced to prefix/suffix maxima of 2^{E_s}/3^s and two-dimensional
  endpoint sweeps (never a seam-triple or sign enumeration);
* the valuation witness in each case, including the sole F0
  3-adic-tie slice S_3=611;
* end-to-end full-word rebuilds on the incumbent 600-point LCG sample
  (seed 1008) and an all-S_1 structured family;
* the five mandatory kill tests, including statement-text fences.

All arithmetic is exact Python integer/rational arithmetic.  The driver writes
only the path passed to --output (default beside itself).  Exit 0 means every
assertion below passed; the JSON report states the exact tested scope.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path


J = 8
R = 6
A_THRESHOLD = 64
C_THRESHOLD = 293
MIDDLE_SPLIT = 229
FRAME_MASK = {"F0": 0b000, "F1": 0b001, "F2": 0b011, "F3": 0b111}


def cf_log2_3(depth: int) -> list[int]:
    """Continued fraction of log_2(3), using exact power comparisons."""
    a, b, c, d = 1, 0, 0, 1
    out: list[int] = []
    for _ in range(depth):
        n = 0
        while True:
            m = n + 1
            lhs, rhs = a - m * c, m * d - b
            if lhs > 0:
                ok = Fraction(3) ** lhs >= Fraction(2) ** rhs
            elif lhs < 0:
                ok = Fraction(2) ** (-rhs) >= Fraction(3) ** (-lhs)
            else:
                ok = 0 >= rhs
            if ok:
                n = m
            else:
                break
        out.append(n)
        a, b, c, d = c, d, a - n * c, b - n * d
    return out


def convergents(cf: list[int]) -> list[tuple[int, int]]:
    pm1, qm1, pm2, qm2 = 1, 0, 0, 1
    out = []
    for a in cf:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, qm2, pm1, qm1 = pm1, qm1, p, q
    return out


def standard_words(cf: list[int], max_j: int) -> list[tuple[int, ...]]:
    words = [(1,), (2,)]
    for j in range(2, max_j + 1):
        words.append(words[j - 1] * cf[j] + words[j - 2])
    return words


def heights(word: tuple[int, ...]) -> list[int]:
    out = [0]
    for e in word:
        out.append(out[-1] + e)
    return out


def rho(word: tuple[int, ...]) -> int:
    """Literal Bohm--Sontacchi numerator, Horner-reassociated."""
    powers2 = [1]
    for _ in range(sum(word)):
        powers2.append(2 * powers2[-1])
    total = 0
    h = 0
    for e in word:
        total = 3 * total + powers2[h]
        h += e
    return total


def hsum(a: int, p: int, q: int) -> int:
    return sum(3 ** ((a - 1 - t) * q) * 2 ** (t * p) for t in range(a))


def continuants(
    cf: list[int], conv: list[tuple[int, int]], max_j: int
) -> tuple[dict[int, int], dict[int, int], dict[tuple[int, int], int]]:
    A: dict[int, int] = {}
    B: dict[int, int] = {}
    K: dict[tuple[int, int], int] = {}
    for n in range(2, max_j + 1):
        p1, q1 = conv[n - 1]
        _, q2 = conv[n - 2]
        A[n] = 3**q2 * hsum(cf[n], p1, q1)
        B[n] = 2 ** (cf[n] * p1)
    for j in range(1, max_j + 1):
        for r in range(j):
            if j == r + 1:
                K[(r, j)] = 1
                continue
            km2, km1 = 0, 1
            for n in range(r + 2, j + 1):
                km2, km1 = km1, A[n] * km1 + B[n] * km2
            K[(r, j)] = km1
    return A, B, K


def valuation(n: int, prime: int) -> int:
    n = abs(n)
    assert n
    v = 0
    while n % prime == 0:
        n //= prime
        v += 1
    return v


def sign(n: int) -> int:
    assert n
    return 1 if n > 0 else -1


class Context:
    def __init__(self):
        self.cf = cf_log2_3(J + 3)
        self.conv = convergents(self.cf)
        self.words = standard_words(self.cf, J)
        self.word = self.words[J]
        self.E = heights(self.word)
        self.A, self.B, self.Ks = continuants(self.cf, self.conv, J)
        self.Ds = [2**p - 3**q for p, q in self.conv[: J + 1]]
        self.rhos = [rho(w) for w in self.words]
        self.p, self.q = self.conv[J]
        self.D = abs(self.Ds[J])
        self.Dr = self.Ds[R]
        self.K = self.Ks[(R, J)]
        self.b = self.conv[R + 1][0] + self.conv[R][0] - 2

    def moved(
        self, seams: tuple[int, int, int], signs: tuple[int, int, int]
    ) -> tuple[int, ...]:
        letters = list(self.word)
        for s, d in zip(seams, signs):
            letters[s - 1] += d
            letters[s] -= d
        return tuple(letters)

    def valid(
        self, seams: tuple[int, int, int], signs: tuple[int, int, int]
    ) -> bool:
        return min(self.moved(seams, signs)) > 0

    def raw_terms(
        self, seams: tuple[int, int, int], signs: tuple[int, int, int]
    ) -> list[tuple[int, int, int]]:
        out = [((-1) ** (R + 1) * self.K, self.b, 0)]
        for s, d in zip(seams, signs):
            u = self.E[s] - (d == -1)
            out.append((sign(self.Dr) * d * abs(self.Dr), u, self.q - 1 - s))
        return out

    def select(
        self, seams: tuple[int, int, int]
    ) -> tuple[str, tuple[int, int, int, int]]:
        s1, s2, s3 = seams
        if s1 >= A_THRESHOLD:
            case = "F0"
        elif s3 <= C_THRESHOLD:
            case = "F3"
        elif s2 <= MIDDLE_SPLIT:
            case = "F2"
        else:
            case = "F1"
        mask = FRAME_MASK[case]
        ks = (0,) + tuple((mask >> i) & 1 for i in range(3))
        return case, ks

    def frame(
        self,
        seams: tuple[int, int, int],
        signs: tuple[int, int, int],
        case: str | None = None,
    ) -> dict:
        if case is None:
            case, ks = self.select(seams)
        else:
            mask = FRAME_MASK[case]
            ks = (0,) + tuple((mask >> i) & 1 for i in range(3))
        raw = self.raw_terms(seams, signs)
        shifted = [
            (co, e2 + k * self.p, e3 - k * self.q)
            for (co, e2, e3), k in zip(raw, ks)
        ]
        m2 = min(e2 for _, e2, _ in shifted)
        m3 = min(e3 for _, _, e3 in shifted)
        components = [
            co * 2 ** (e2 - m2) * 3 ** (e3 - m3)
            for co, e2, e3 in shifted
        ]
        return {
            "case": case,
            "ks": ks,
            "raw": raw,
            "shifted": shifted,
            "m2": m2,
            "m3": m3,
            "components": components,
            "Cp": sum(components),
        }


def ratio_gt(a: tuple[int, int, int], b: tuple[int, int, int]) -> bool:
    return a[0] * b[1] > b[0] * a[1]


def ratio_extrema(ctx: Context):
    """Exact prefix/suffix argmax tables for R_s=2^{E_s}/3^s."""
    q, E = ctx.q, ctx.E
    ratios = [None] + [(2 ** E[s], 3**s, s) for s in range(1, q)]
    pref = [None] * q
    best = ratios[1]
    for s in range(1, q):
        if ratio_gt(ratios[s], best):
            best = ratios[s]
        pref[s] = best
    suff = [None] * q
    best = ratios[q - 1]
    for s in range(q - 1, 0, -1):
        if ratio_gt(ratios[s], best):
            best = ratios[s]
        suff[s] = best
    return pref, suff


def update_worst(worst: tuple[int, tuple] | None, values: list[int], meta: tuple):
    i, value = max(enumerate(values), key=lambda z: z[1])
    item = (value, meta + (i,))
    if worst is None or item[0] > worst[0]:
        return item
    return worst


def endpoint_proof(ctx: Context) -> dict:
    """Prove the four sign-uniform Archimedean endpoint inequalities."""
    p, q, E, b, K, Dr, D = (
        ctx.p,
        ctx.q,
        ctx.E,
        ctx.b,
        ctx.K,
        abs(ctx.Dr),
        ctx.D,
    )
    pref, suff = ratio_extrema(ctx)
    worst: dict[str, tuple[int, tuple] | None] = {
        "F0": None,
        "F1": None,
        "F2": None,
        "F3": None,
    }
    rows = {"F0": 0, "F1": 0, "F2": 0, "F3": 0}

    # F0 case: S1>=64.  Include s=S1 in the suffix maximum; this is a
    # conservative enlargement of the distinct later-seam domain.
    for s1 in range(A_THRESHOLD, q - 2):
        ell = min(b, E[s1] - 1)
        arg = suff[s1][2]
        values = [
            K * 2 ** (b - ell),
            Dr * 2 ** (E[arg] - ell) * 3 ** (q - 1 - arg),
        ]
        assert all(4 * x < D for x in values)
        worst["F0"] = update_worst(worst["F0"], values, (s1, arg, ell))
        rows["F0"] += 1

    # F3 case: S3<=293.  One prefix maximum bounds all defect terms.
    for s3 in range(3, C_THRESHOLD + 1):
        arg = pref[s3][2]
        values = [
            K * 3 ** (s3 + 1),
            Dr * 2 ** (E[arg] + p - b) * 3 ** (s3 - arg),
        ]
        assert all(4 * x < D for x in values)
        worst["F3"] = update_worst(worst["F3"], values, (s3, arg))
        rows["F3"] += 1

    # F2 rectangle after F0,F3 fail: S2<=229 and S3>=294.  A prefix
    # maximum bounds the first defect; the other three terms are explicit.
    for s2 in range(2, MIDDLE_SPLIT + 1):
        arg1 = pref[s2 - 1][2]
        for s3 in range(max(C_THRESHOLD + 1, s2 + 1), q):
            ell = min(b, E[s3] - 1)
            values = [
                K * 2 ** (b - ell) * 3 ** (s2 + 1),
                Dr * 2 ** (E[arg1] + p - ell) * 3 ** (s2 - arg1),
                Dr * 2 ** (E[s2] + p - ell),
                Dr * 2 ** (E[s3] - ell) * 3 ** (q + s2 - s3),
            ]
            assert all(4 * x < D for x in values)
            worst["F2"] = update_worst(
                worst["F2"], values, (s2, s3, arg1, ell)
            )
            rows["F2"] += 1

    # F1 rectangle after F0,F3 fail: S1<=63 and S2>=230.  A suffix
    # maximum bounds the third defect.
    for s1 in range(1, A_THRESHOLD):
        for s2 in range(max(MIDDLE_SPLIT + 1, s1 + 1), q - 1):
            ell = min(b, E[s2] - 1)
            arg3 = suff[s2 + 1][2]
            values = [
                K * 2 ** (b - ell) * 3 ** (s1 + 1),
                Dr * 2 ** (E[s1] + p - ell),
                Dr * 2 ** (E[s2] - ell) * 3 ** (q + s1 - s2),
                Dr * 2 ** (E[arg3] - ell) * 3 ** (q + s1 - arg3),
            ]
            assert all(4 * x < D for x in values)
            worst["F1"] = update_worst(
                worst["F1"], values, (s1, s2, arg3, ell)
            )
            rows["F1"] += 1

    expected = {
        "F0": K * 2**466,
        "F1": K * 2**203 * 3**64,
        "F2": K * 2**102 * 3**230,
        "F3": K * 3**294,
    }
    out = {}
    for case in ("F0", "F1", "F2", "F3"):
        assert worst[case] is not None
        magnitude, where = worst[case]
        assert magnitude == expected[case], (case, magnitude, expected[case], where)
        out[case] = {
            "endpoint_rows_checked": rows[case],
            "worst_endpoint": where,
            "worst_magnitude": magnitude,
            "four_times_worst": 4 * magnitude,
            "D_minus_four_times_worst": D - 4 * magnitude,
        }
    return {
        "reduction": (
            "one-dimensional exact prefix/suffix ratio maxima and "
            "two-dimensional endpoint sweeps; no seam triples or signs"
        ),
        "case_totality": (
            "S1>=64; else S3<=293; else S2<=229; else S2>=230"
        ),
        "cases": out,
    }


def witness_proof(ctx: Context) -> dict:
    """Verify all valuation-witness clauses, including F0's sole tie."""
    assert ctx.K % 2 == 1 and abs(ctx.Dr) % 2 == 1
    assert valuation(ctx.K, 3) == 53
    assert valuation(ctx.Dr, 3) == 0
    assert ctx.q - 1 - valuation(ctx.K, 3) == 611

    # The shifted F1/F2/F3 frame has its last traded defect as the unique
    # 3-minimum.  The exponent differences are positive solely from
    # S1<S2<S3<q; D6 is a 3-unit.  Check the entire seam-coordinate range.
    shifted_rows = 0
    for case, traded in (("F1", 1), ("F2", 2), ("F3", 3)):
        for seams in (
            (1, 2, 3),
            (1, 2, ctx.q - 1),
            (1, ctx.q - 2, ctx.q - 1),
        ):
            # Coordinates suffice; signs do not affect 3-valuations.
            fr = ctx.frame(seams, (1, 1, 1), case)
            v3 = [valuation(x, 3) for x in fr["components"]]
            z = [i for i, v in enumerate(v3) if v == min(v3)]
            assert z == [traded], (case, seams, v3, z)
            shifted_rows += 1

    # At F0, defect 3 has strictly smaller 3-valuation than defects 1,2.
    # It ties the base only at S3=611; otherwise the minimum is unique.
    for s3 in range(3, ctx.q):
        vals = [valuation(ctx.K, 3), ctx.q - 1 - s3]
        if s3 == 611:
            assert vals[0] == vals[1]
        else:
            assert vals[0] != vals[1]

    # Exceptional slice.  Search only the two-seam endpoint table at fixed
    # S3=611.  Potential even 2-minimum multiplicity is decided by
    # (S1,S2,d1,d2); only those potential rows rebuild the word for d3=+-1.
    potential_even = 0
    valid_even = 0
    max_prefix_v2 = -1
    min_last_v2 = 10**9
    unique_shapes = set()
    for s1 in range(A_THRESHOLD, 611 - 1):
        for s2 in range(s1 + 1, 611):
            for d1, d2 in itertools.product((1, -1), repeat=2):
                u1 = ctx.E[s1] - (d1 == -1)
                u2 = ctx.E[s2] - (d2 == -1)
                u3_floor = ctx.E[611] - 1
                vals = [ctx.b, u1, u2, u3_floor]
                z = [i for i, x in enumerate(vals) if x == min(vals)]
                if len(z) % 2:
                    continue
                potential_even += 1
                for d3 in (1, -1):
                    seams = (s1, s2, 611)
                    signs = (d1, d2, d3)
                    if not ctx.valid(seams, signs):
                        continue
                    fr = ctx.frame(seams, signs, "F0")
                    v2 = [valuation(x, 2) for x in fr["components"]]
                    z_actual = [i for i, v in enumerate(v2) if v == min(v2)]
                    if len(z_actual) % 2:
                        continue
                    valid_even += 1
                    unique_shapes.add((s1, d1))
                    prefix_v2 = valuation(sum(fr["components"][:3]), 2)
                    last_v2 = valuation(fr["components"][3], 2)
                    assert prefix_v2 < last_v2
                    max_prefix_v2 = max(max_prefix_v2, prefix_v2)
                    min_last_v2 = min(min_last_v2, last_v2)

    assert unique_shapes == {(358, -1)}
    assert valid_even == 297
    assert max_prefix_v2 == 168
    assert min_last_v2 == 400

    # The exact height-table equations behind the 84/168 subcase.
    h0 = [
        (s, d)
        for s in range(1, ctx.q)
        for d in (1, -1)
        if ctx.E[s] - (d == -1) - ctx.b == 0
    ]
    h84 = [
        (s, d)
        for s in range(1, ctx.q)
        for d in (1, -1)
        if ctx.E[s] - (d == -1) - ctx.b == 84
    ]
    assert h0 == [(358, -1)]
    assert h84 == [(411, -1)]
    tie = ctx.frame((358, 411, 611), (-1, -1, 1), "F0")
    assert valuation(sum(tie["components"][:3]), 2) == 168

    return {
        "F1_F2_F3": (
            "last traded defect is the unique 3-adic minimum; "
            "9 coordinate boundary rows checked"
        ),
        "F0_unique_3_minimum_except_S3": 611,
        "F0_exception": {
            "potential_even_pair_rows": potential_even,
            "letter_valid_even_rows": valid_even,
            "only_S1_d1_shape": [358, -1],
            "max_v2_first_three_block": max_prefix_v2,
            "min_v2_last_term": min_last_v2,
            "height_solutions_u1_equals_b": h0,
            "height_solutions_u2_minus_b_equals_84": h84,
            "tie_subcase_v2": 168,
        },
        "shifted_coordinate_boundary_rows": shifted_rows,
    }


def witness_for_frame(fr: dict) -> str:
    case = fr["case"]
    comps = fr["components"]
    if case != "F0":
        v3 = [valuation(x, 3) for x in comps]
        z = [i for i, v in enumerate(v3) if v == min(v3)]
        expected = {"F1": 1, "F2": 2, "F3": 3}[case]
        assert z == [expected]
        return "W3_UNIQUE_LAST_TRADED_DEFECT"
    v3 = [valuation(x, 3) for x in comps]
    z3 = [i for i, v in enumerate(v3) if v == min(v3)]
    if len(z3) == 1:
        return "W3_UNIQUE"
    v2 = [valuation(x, 2) for x in comps]
    z2 = [i for i, v in enumerate(v2) if v == min(v2)]
    if len(z2) % 2 == 1:
        return "W2_ODD_MINIMUM_COUNT"
    assert valuation(sum(comps[:3]), 2) < valuation(comps[3], 2)
    return "W2_BLOCK"


def check_configuration(
    ctx: Context,
    seams: tuple[int, int, int],
    signs: tuple[int, int, int],
) -> tuple[str, str]:
    assert 1 <= seams[0] < seams[1] < seams[2] <= ctx.q - 1
    moved = ctx.moved(seams, signs)
    assert min(moved) > 0
    fr = ctx.frame(seams, signs)
    components = fr["components"]
    assert all(4 * abs(x) < ctx.D for x in components)
    witness = witness_for_frame(fr)
    assert fr["Cp"] != 0 and abs(fr["Cp"]) < ctx.D

    # Full rebuild at the word level and both congruence links.
    moved_rho = rho(moved)
    raw_C = sum(co * 2**e2 * 3**e3 for co, e2, e3 in fr["raw"])
    assert (raw_C - ctx.Dr * moved_rho) % ctx.D == 0
    # Inverse-free unit chain: m2>=0 and m3<=0 because the untraded
    # base has exponent pair (b,0).
    assert fr["m2"] >= 0 and fr["m3"] <= 0
    assert (
        pow(3, -fr["m3"], ctx.D) * raw_C
        - pow(2, fr["m2"], ctx.D) * fr["Cp"]
    ) % ctx.D == 0
    assert moved_rho % ctx.D != 0
    return fr["case"], witness


def lcg(seed: int):
    x = seed
    while True:
        x = (1103515245 * x + 12345) % (1 << 31)
        yield x


def end_to_end(ctx: Context) -> dict:
    case_counts: dict[str, int] = {}
    witness_counts: dict[str, int] = {}

    def book(seams, signs):
        case, witness = check_configuration(ctx, seams, signs)
        case_counts[case] = case_counts.get(case, 0) + 1
        witness_counts[witness] = witness_counts.get(witness, 0) + 1

    # Exact incumbent stream: seed 1000+j=1008, 600 accepted letter-valid rows.
    g = lcg(1008)
    sampled = 0
    while sampled < 600:
        seams = tuple(
            sorted(
                {
                    next(g) % (ctx.q - 1) + 1,
                    next(g) % (ctx.q - 1) + 1,
                    next(g) % (ctx.q - 1) + 1,
                }
            )
        )
        if len(seams) != 3:
            continue
        signs = tuple(1 if (next(g) >> 7) & 1 else -1 for _ in range(3))
        if not ctx.valid(seams, signs):
            continue
        book(seams, signs)
        sampled += 1

    # Every S1 at which an interior triple can start; tight, medium, and
    # wide gap families; all eight signs.  Invalid moved words are counted
    # but correctly lie outside the theorem's letter-valid domain.
    structured_geometry = 0
    structured_letter_valid = 0
    s1_with_geometry = set()
    pattern_counts: dict[str, dict[str, int]] = {}
    for s1 in range(1, ctx.q - 2):
        gap = max(2, (ctx.q - s1) // 3)
        patterns = {
            "tight_1_1": (s1, s1 + 1, s1 + 2),
            "tight_1_2": (s1, s1 + 1, s1 + 3),
            "medium_2_3": (s1, s1 + 2, s1 + 5),
            "wide_dynamic_thirds": (s1, s1 + gap, s1 + 2 * gap),
        }
        for name, seams in patterns.items():
            if seams[2] >= ctx.q or len(set(seams)) != 3:
                continue
            s1_with_geometry.add(s1)
            pc = pattern_counts.setdefault(name, {"formal": 0, "letter_valid": 0})
            for signs in itertools.product((1, -1), repeat=3):
                structured_geometry += 1
                pc["formal"] += 1
                if not ctx.valid(seams, signs):
                    continue
                structured_letter_valid += 1
                pc["letter_valid"] += 1
                book(seams, signs)
    assert s1_with_geometry == set(range(1, ctx.q - 2))

    return {
        "LCG": {
            "seed": 1008,
            "letter_valid_tested": sampled,
            "certified": sampled,
            "full_word_rebuilds": sampled,
        },
        "structured": {
            "S1_range": [1, ctx.q - 3],
            "S1_values_with_geometry": len(s1_with_geometry),
            "formal_pattern_sign_rows": structured_geometry,
            "letter_valid_tested": structured_letter_valid,
            "certified": structured_letter_valid,
            "full_word_rebuilds": structured_letter_valid,
            "patterns": pattern_counts,
        },
        "case_counts": dict(sorted(case_counts.items())),
        "witness_counts": dict(sorted(witness_counts.items())),
        "self_check_failures": 0,
    }


def determinant_and_w2s(ctx: Context) -> dict:
    lhs = ctx.rhos[J] * ctx.Dr - ctx.rhos[R] * ctx.Ds[J]
    rhs = (-1) ** (R + 1) * 2**ctx.b * ctx.K
    assert lhs == rhs
    assert math.gcd(abs(ctx.Dr), ctx.D) == 1
    Hj = hsum(ctx.cf[J], ctx.conv[J - 1][0], ctx.conv[J - 1][1])
    assert ctx.K == ctx.A[J] == 3 ** ctx.conv[J - 2][1] * Hj
    w2s_rhs = (
        (-1) ** (J - 1)
        * 3 ** ctx.conv[J - 2][1]
        * Hj
        * 2 ** (ctx.conv[J - 1][0] + ctx.conv[J - 2][0] - 2)
    )
    assert rhs == w2s_rhs

    # Predicate-for-predicate term tuple: fold W2S's 3^{q_{j-2}} into
    # A_j=K, exactly the whole-base convention required by this door.
    test_seams = (64, 230, 611)
    for signs in itertools.product((1, -1), repeat=3):
        ours = ctx.raw_terms(test_seams, signs)
        w2s = [
            ((-1) ** (J - 1) * 3 ** ctx.conv[J - 2][1] * Hj, ctx.b, 0)
        ] + ours[1:]
        assert ours == w2s
        for case in FRAME_MASK:
            fr1 = ctx.frame(test_seams, signs, case)
            # Reconstruct from the independently named W2S tuple.
            mask = FRAME_MASK[case]
            ks = (0,) + tuple((mask >> i) & 1 for i in range(3))
            shifted = [
                (co, e2 + k * ctx.p, e3 - k * ctx.q)
                for (co, e2, e3), k in zip(w2s, ks)
            ]
            m2 = min(e2 for _, e2, _ in shifted)
            m3 = min(e3 for _, _, e3 in shifted)
            cp = sum(
                co * 2 ** (e2 - m2) * 3 ** (e3 - m3)
                for co, e2, e3 in shifted
            )
            assert (m2, m3, cp) == (fr1["m2"], fr1["m3"], fr1["Cp"])

    return {
        "determinant_identity": "PASS",
        "r": R,
        "j": J,
        "m": J - R,
        "K_equals_Aj": True,
        "W2S_integer_equality": True,
        "W2S_predicate_tuple_checks": 8 * 4,
        "gcd_D6_D8": 1,
    }


def extract_statement(dossier: Path) -> str:
    text = dossier.read_text()
    m = re.search(
        r"<!-- BEGIN PRECISE STATEMENT -->(.*?)<!-- END PRECISE STATEMENT -->",
        text,
        flags=re.S,
    )
    assert m, "dossier lacks precise-statement sentinels"
    return m.group(1)


def kill_tests(ctx: Context, dossier: Path) -> dict:
    statement = extract_statement(dossier)

    # 1. The 3n-1 twin is real but outside every convergent cell claimed.
    twin_D = 2**11 - 3**7
    twin_rho = 2363
    convergent_pairs = {(q, p) for p, q in ctx.conv}
    assert twin_D == -139 and twin_rho == 17 * 139
    assert (7, 11) not in convergent_pairs
    assert "3n-1 twin" in statement and "(7,11)" in re.sub(r"\s+", "", statement)
    assert "convergent" in statement.lower()

    # 2. The m=2/W2S predicate comparison is run above and carried in text.
    assert "W2S" in statement and "K_{6,8}=A_8" in statement

    # 3. Covariance control.  At c=-1 every component negates and the
    # residue/divisibility certificate is unchanged.  At the saturation
    # scale c*=|D8|, divisibility is automatic and the strict size predicate
    # refuses to fire; therefore no scale-covariant positivity inference is
    # being used.
    g = lcg(1008)
    while True:
        seams = tuple(
            sorted(
                {
                    next(g) % (ctx.q - 1) + 1,
                    next(g) % (ctx.q - 1) + 1,
                    next(g) % (ctx.q - 1) + 1,
                }
            )
        )
        if len(seams) != 3:
            continue
        signs = tuple(1 if (next(g) >> 7) & 1 else -1 for _ in range(3))
        if ctx.valid(seams, signs):
            break
    fr = ctx.frame(seams, signs)
    plus = fr["components"]
    minus = [-x for x in plus]
    saturated = [ctx.D * x for x in plus]
    assert sum(minus) == -sum(plus)
    assert max(map(abs, minus)) == max(map(abs, plus))
    assert not all(4 * abs(x) < ctx.D for x in saturated)
    assert "c-scaling covariance" in statement
    assert "residue/divisibility" in statement
    assert "positivity" in statement

    # 4. Barrier fences must occur inside the precise theorem statement.
    for label in ("L5", "L118", "L167"):
        assert label in statement
    assert "no descent" in statement.lower()

    # 5. Both census conventions and the exact base boundary occur inside
    # the statement.  The formal counts are independently recomputed.
    expected_all = [80, 1760, 85280, 187408]
    expected_interior = [32, 1320, 79040, 176800]
    got_all, got_interior = [], []
    for level in (3, 4, 5, 6):
        q = ctx.conv[level][1]
        got_all.append(math.comb(q, 3) * 8)
        got_interior.append(math.comb(q - 1, 3) * 8)
    assert got_all == expected_all and got_interior == expected_interior
    required_phrases = (
        "all-cyclic absolute-seam census",
        "interior-only standard-cut census",
        "80 / 1,760 / 85,280 / 187,408",
        "32 / 1,320 / 79,040 / 176,800",
        "quotients 23 and 53",
        "23, 20, 53, 65, 85, 16, 61",
    )
    for phrase in required_phrases:
        assert phrase in statement

    return {
        "1_twin": {
            "D": twin_D,
            "rho": twin_rho,
            "divisible": twin_rho % abs(twin_D) == 0,
            "pair_7_11_is_convergent": False,
            "result": "PASS: real twin remains outside the conclusion",
        },
        "2_m2_W2S": "PASS: integer, term tuple, and 32 frame predicates agree",
        "3_c_scaling_covariance": {
            "sample_seams": seams,
            "sample_signs": signs,
            "c_minus_one_negates_exactly": True,
            "c_star_D_size_predicate_fires": False,
            "result": "PASS: conclusion uses residue/divisibility, not positivity",
        },
        "4_barrier_fences_in_statement": {
            "L5": True,
            "L118": True,
            "L167": True,
        },
        "5_census_conventions": {
            "all_cyclic_absolute_seams": got_all,
            "interior_only_standard_cut": got_interior,
            "result": "PASS: conventions and j=3 formal-hit quotients stated",
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("output") / "rule_certify_j8_output.json",
    )
    ap.add_argument(
        "--dossier",
        type=Path,
        default=Path(__file__).with_name("output") / "rule_dossier.md",
    )
    args = ap.parse_args()
    ctx = Context()

    # Fixed constants are part of the claim, not remembered inputs.
    assert ctx.cf[:10] == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23]
    assert ctx.conv[J] == (1054, 665)
    assert ctx.conv[R] == (84, 53)
    assert ctx.b == 567
    assert ctx.Dr == -40432553845953101497907
    assert (
        ctx.D
        == 8426554879358187467321365469295684725691743009932413297303662014570113188669615034834148586581259763505516577884907331991335330822737444940972251074914079428972758325698949459347347336137715887865163586364384528929183721216674294155918078679167336367555277990877513145621213299264598695603746333996002928683421859
    )
    assert (
        ctx.K
        == 3870637261798984270046795034286332325048421762890362012496343441667392302630336227545744357147113575485005068172281567883333113070126040183225416253753179727571322651317003
    )

    report = {
        "claim": (
            "The four-case r=6 staircase-prefix rule certifies every "
            "letter-valid interior three-unit configuration at j=8."
        ),
        "standing": "author-recorded, tier 0, audit open",
        "arithmetic": "exact integers/Fraction only",
        "constants": {
            "j": J,
            "p8": ctx.p,
            "q8": ctx.q,
            "r": R,
            "m": J - R,
            "b": ctx.b,
            "D6": ctx.Dr,
            "D8_abs": ctx.D,
            "K_6_8": ctx.K,
        },
        "selector": [
            {"case": "F0", "condition": "S1>=64", "k": [0, 0, 0, 0]},
            {
                "case": "F3",
                "condition": "S1<=63 and S3<=293",
                "k": [0, 1, 1, 1],
            },
            {
                "case": "F2",
                "condition": "S1<=63, S3>=294, S2<=229",
                "k": [0, 1, 1, 0],
            },
            {
                "case": "F1",
                "condition": "S1<=63, S3>=294, S2>=230",
                "k": [0, 1, 0, 0],
            },
        ],
    }
    report["determinant_W2S_gcd"] = determinant_and_w2s(ctx)
    report["endpoint_proof"] = endpoint_proof(ctx)
    report["valuation_proof"] = witness_proof(ctx)
    report["end_to_end"] = end_to_end(ctx)
    report["kill_tests"] = kill_tests(ctx, args.dossier)
    report["failures"] = []

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"FAIL: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise
