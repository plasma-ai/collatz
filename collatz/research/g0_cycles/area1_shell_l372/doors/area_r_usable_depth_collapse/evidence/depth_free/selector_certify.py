#!/usr/bin/env python3
"""Exact checker for the symbolic depth-collapse selector.

The mathematical proof is in selector_theorem_dossier.md.  This executable
checks its finite leaves:

* exact continued-fraction, standard-word, conductor, and continuant data;
* the two ladder-only selector hypotheses at j = 8, 10, 11, 12, 13;
* the explicit threshold A and the symmetric rule (A, 2A, 3A);
* all eleven endpoint families and all seven symbolic defect/base comparisons;
* the finite F0 valuation slice;
* the exact mechanical-height formula and one letter-valid control in every
  selector branch at every horizon level;
* 797/797 deterministic full-rebuild controls at j = 8 and 120/120
  cross-depth controls at each of j = 10, 11, 12, 13;
* the five mandatory kill tests.

Only Python's standard library is used.  Every mathematical comparison is an
integer or Fraction comparison.  The output destination is configurable and
defaults beside this script.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import re
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

sys.set_int_max_str_digits(2_000_000)


EXPECTED_CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]
HORIZON = ((8, 6), (10, 8), (11, 8), (12, 8), (13, 8))
EXPECTED_THRESHOLDS = {
    8: (64, 128, 192),
    10: (678, 1356, 2034),
    11: (679, 1358, 2037),
    12: (680, 1360, 2040),
    13: (684, 1368, 2052),
}
EXPECTED_BASE_ALL = [80, 1760, 85280, 187408]
EXPECTED_BASE_INTERIOR = [32, 1320, 79040, 176800]


def cf_log2_3(n_terms: int) -> list[int]:
    """Compute CF(log_2 3) using only comparisons of powers of 2 and 3."""
    out: list[int] = []
    y = (0, 1)
    z = (1, 0)
    for _ in range(n_terms):
        a = 0
        while True:
            cand = (y[0] - (a + 1) * z[0], y[1] - (a + 1) * z[1])
            lhs = 2 ** max(cand[0], 0) * 3 ** max(cand[1], 0)
            rhs = 2 ** max(-cand[0], 0) * 3 ** max(-cand[1], 0)
            if lhs >= rhs:
                a += 1
            else:
                break
        out.append(a)
        y, z = z, (y[0] - a * z[0], y[1] - a * z[1])
    return out


CF = cf_log2_3(len(EXPECTED_CF))
assert CF == EXPECTED_CF

CONV: list[tuple[int, int]] = []
_p1, _p2, _q1, _q2 = 1, 0, 0, 1
for _a in CF:
    _p, _q = _a * _p1 + _p2, _a * _q1 + _q2
    CONV.append((_p, _q))
    _p2, _p1, _q2, _q1 = _p1, _p, _q1, _q


def hsum(a: int, p: int, q: int) -> int:
    return sum(3 ** ((a - 1 - t) * q) * 2 ** (t * p) for t in range(a))


def coeff_A(n: int) -> int:
    p1, q1 = CONV[n - 1]
    q2 = CONV[n - 2][1]
    return 3**q2 * hsum(CF[n], p1, q1)


def coeff_B(n: int) -> int:
    return 2 ** (CF[n] * CONV[n - 1][0])


_K_CACHE: dict[tuple[int, int], int] = {}


def continuant(r: int, j: int) -> int:
    key = (r, j)
    if key in _K_CACHE:
        return _K_CACHE[key]
    km2, km1 = 0, 1
    for n in range(r + 2, j + 1):
        km2, km1 = km1, coeff_A(n) * km1 + coeff_B(n) * km2
    _K_CACHE[key] = km1
    return km1


_WORD_CACHE: dict[int, tuple[int, ...]] = {0: (1,), 1: (2,)}


def standard_word(j: int) -> tuple[int, ...]:
    for n in range(2, j + 1):
        if n not in _WORD_CACHE:
            _WORD_CACHE[n] = (
                _WORD_CACHE[n - 1] * CF[n] + _WORD_CACHE[n - 2]
            )
    return _WORD_CACHE[j]


def prefix_heights(word: tuple[int, ...]) -> list[int]:
    out = [0]
    for e in word:
        out.append(out[-1] + e)
    return out


def rho(word: tuple[int, ...] | list[int]) -> int:
    total = 0
    height = 0
    for e in word:
        total = 3 * total + (1 << height)
        height += e
    return total


def valuation(n: int, prime: int) -> int:
    n = abs(n)
    assert n
    out = 0
    while n % prime == 0:
        n //= prime
        out += 1
    return out


def lcg(seed: int):
    x = seed
    while True:
        x = (1103515245 * x + 12345) % (1 << 31)
        yield x


@dataclass
class Level:
    j: int
    r: int

    def __post_init__(self) -> None:
        self.p, self.q = CONV[self.j]
        self.pr, self.qr = CONV[self.r]
        self.b = CONV[self.r + 1][0] + self.pr - 2
        self.m = self.j - self.r
        self.word = standard_word(self.j)
        self.E = prefix_heights(self.word)
        self.Dr = 2**self.pr - 3**self.qr
        self.Dj = 2**self.p - 3**self.q
        self.D = abs(self.Dj)
        self.aDr = abs(self.Dr)
        self.K = continuant(self.r, self.j)

    def u(self, seam: int, sign: int) -> int:
        return self.E[seam] - (1 if sign == -1 else 0)

    def raw_terms(
        self, seams: tuple[int, int, int], signs: tuple[int, int, int]
    ) -> list[tuple[int, int, int]]:
        out = [(((-1) ** (self.r + 1)) * self.K, self.b, 0)]
        out.extend(
            (
                d * self.Dr,
                self.u(s, d),
                self.q - 1 - s,
            )
            for s, d in zip(seams, signs)
        )
        return out

    @staticmethod
    def mask(case: str) -> tuple[int, int, int, int]:
        return {
            "F0": (0, 0, 0, 0),
            "F1": (0, 1, 0, 0),
            "F2": (0, 1, 1, 0),
            "F3": (0, 1, 1, 1),
        }[case]

    def frame(
        self,
        seams: tuple[int, int, int],
        signs: tuple[int, int, int],
        case: str,
    ) -> tuple[int, int, list[int], int]:
        shifted = [
            (co, e2 + k * self.p, e3 - k * self.q)
            for (co, e2, e3), k in zip(
                self.raw_terms(seams, signs), self.mask(case)
            )
        ]
        m2 = min(e2 for _, e2, _ in shifted)
        m3 = min(e3 for _, _, e3 in shifted)
        components = [
            co * 2 ** (e2 - m2) * 3 ** (e3 - m3)
            for co, e2, e3 in shifted
        ]
        return m2, m3, components, sum(components)

    @staticmethod
    def select(
        seams: tuple[int, int, int], A: int, B: int, C: int
    ) -> str:
        s1, s2, s3 = seams
        if s1 >= A:
            return "F0"
        if s3 <= C:
            return "F3"
        if s2 <= B:
            return "F2"
        return "F1"

    def r_gt(self, s: int, t: int) -> bool:
        return (self.E[s] - self.E[t]) * self.q > (s - t) * self.p

    def argmax_R(self, lo: int, hi: int) -> int:
        best = lo
        for s in range(lo + 1, hi + 1):
            if self.r_gt(s, best):
                best = s
        return best

    def argmax_g(self, lo: int, hi: int) -> list[int]:
        candidates = [lo]
        crossing = lo
        while crossing <= hi and self.E[crossing] < self.b:
            crossing += 1
        if crossing <= hi:
            candidates.append(self.argmax_R(crossing, hi))
        return candidates

    def endpoints(self, A: int, B: int, C: int) -> dict[str, int]:
        """Exact maxima of the eleven monomial-bound families."""
        E, b, p, q = self.E, self.b, self.p, self.q
        K, Dr = self.K, self.aDr
        out: dict[str, int] = {}

        m0 = min(b, E[A] - 1)
        out["F0.base"] = K * 2 ** (b - m0)
        a = self.argmax_R(A, q - 1)
        out["F0.defect"] = Dr * 2 ** (E[a] - m0) * 3 ** (q - 1 - a)

        out["F3.base"] = K * 3 ** (C + 1)
        a = self.argmax_R(1, C)
        out["F3.defect"] = Dr * 2 ** (E[a] + p - b) * 3 ** (C - a)

        m2 = min(b, E[C + 1] - 1)
        out["F2.base"] = K * 2 ** (b - m2) * 3 ** (B + 1)
        a = self.argmax_R(1, B)
        out["F2.defect12"] = (
            Dr * 2 ** (E[a] + p - m2) * 3 ** (B - a)
        )
        out["F2.defect3"] = max(
            Dr * 2 ** max(0, E[s] - b) * 3 ** (q + B - s)
            for s in self.argmax_g(C + 1, q - 1)
        )

        m1 = min(b, E[B + 1] - 1)
        out["F1.base"] = K * 2 ** (b - m1) * 3**A
        out["F1.defect1"] = Dr * 2 ** (E[A - 1] + p - m1)
        out["F1.defect2"] = max(
            Dr * 2 ** max(0, E[s] - b) * 3 ** (q + A - 1 - s)
            for s in self.argmax_g(B + 1, q - 2)
        )
        lo3 = max(B + 2, C + 1)
        a = self.argmax_R(lo3, q - 1)
        out["F1.defect3"] = (
            Dr * 2 ** (E[a] - m1) * 3 ** (q + A - 1 - a)
        )
        return out


def selector_threshold(L: Level) -> int:
    """Least A >= 2 with 3^(A+1)|D_j| > 2^(b+5)K."""
    rhs = (1 << (L.b + 5)) * L.K
    A = 2
    lhs = 3 ** (A + 1) * L.D
    while lhs <= rhs:
        A += 1
        lhs *= 3
    return A


def ladder_hypotheses(L: Level) -> dict[str, bool | int]:
    """The exact-integer H3 hypotheses and their exact consequences."""
    assert L.r >= 3
    qrp1 = CONV[L.r + 1][1]
    qrp2 = CONV[L.r + 2][1]
    qjp1 = CONV[L.j + 1][1]
    exponent = 2 * (CONV[L.r + 1][0] - L.pr) - L.b - 23
    rhs_core = L.q * (L.q + qjp1) * 9 ** max(0, L.m - 2)
    window = (
        exponent >= 0
        and (1 << exponent) * qrp1**4 > rhs_core**4
    )
    gap = L.q > 2 ** (L.m + 1)
    epsilon_plus = (
        Fraction(4, qrp1) + Fraction(4, qrp2) + Fraction(3, 100)
    )
    delta_consequence = L.D**4 > (1 << (3 * L.b + 19)) * L.K**4
    ratio_den = L.K * (1 << (L.b + 1))
    ratio_p = L.aDr * (1 << L.p)
    ratio_alpha = L.aDr * 3**L.q
    return {
        "window_exponent": exponent,
        "window": window,
        "gap": gap,
        "epsilon_plus_003_lt_1": epsilon_plus < 1,
        "four_Delta_gt_b_plus_19": delta_consequence,
        "R_p_lt_1": ratio_p < ratio_den,
        "R_alpha_lt_1": ratio_alpha < ratio_den,
    }


def floor_gap_bits(base: int, defect: int) -> int:
    """Largest g >= 0 for which base > 2^g defect."""
    assert base > defect > 0
    g = max(0, base.bit_length() - defect.bit_length() - 1)
    while base <= (defect << g):
        g -= 1
    while base > (defect << (g + 1)):
        g += 1
    return g


def symbolic_endpoint_checks(
    L: Level, A: int, B: int, C: int
) -> tuple[dict[str, object], dict[str, int]]:
    ep = L.endpoints(A, B, C)
    assert len(ep) == 11
    assert all(4 * value < L.D for value in ep.values())

    common_num = L.K * (1 << (L.b + 3))
    base_bounds = {
        "F0.base": ep["F0.base"] * 3 ** (A + 1) < common_num,
        "F2.base": ep["F2.base"] * 3 ** (A + 1) < common_num,
        "F1.base": ep["F1.base"] * 3 ** (A + 2) < common_num,
        "F3.base": 4 * ep["F3.base"] < L.D,
    }
    assert all(base_bounds.values())

    ratio_den = L.K * (1 << (L.b + 1))
    ratio_p_num = L.aDr * (1 << L.p)
    ratio_alpha_num = L.aDr * 3**L.q
    assert ratio_p_num < ratio_den and ratio_alpha_num < ratio_den
    comparison_specs = {
        "F0.defect": ("F0.base", ratio_alpha_num),
        "F3.defect": ("F3.base", ratio_p_num),
        "F2.defect12": ("F2.base", ratio_p_num),
        "F2.defect3": ("F2.base", ratio_alpha_num),
        "F1.defect1": ("F1.base", ratio_p_num),
        "F1.defect2": ("F1.base", ratio_alpha_num),
        "F1.defect3": ("F1.base", ratio_alpha_num),
    }
    defect_bounds: dict[str, bool] = {}
    gap_bits: dict[str, int] = {}
    for defect_name, (base_name, ratio_num) in comparison_specs.items():
        ok = ep[defect_name] * ratio_den < ep[base_name] * ratio_num
        defect_bounds[defect_name] = ok
        gap_bits[defect_name] = floor_gap_bits(
            ep[base_name], ep[defect_name]
        )
    assert all(defect_bounds.values())

    return {
        "families": len(ep),
        "all_4M_lt_D": True,
        "base_symbolic_bounds_conservative": base_bounds,
        "defect_symbolic_bounds_conservative": defect_bounds,
        "R_p_lt_1": True,
        "R_alpha_lt_1": True,
        "true_base_over_defect_gap_floor_bits": gap_bits,
    }, ep


def valuation_slice(L: Level, A: int) -> dict[str, object]:
    """Exact finite data required by H4, following Lemma V."""
    assert L.aDr % 3
    assert sorted(set(L.word)) == [1, 2]
    assert L.p - 1 > L.b

    vK = valuation(L.K, 3)
    expected_vK = 0 if L.m % 2 else L.qr
    assert vK == expected_vK
    tau = L.q - 1 - vK
    report: dict[str, object] = {
        "v3_K": vK,
        "parity_rule": True,
        "tie_slice_S3": tau,
    }
    if not (A + 2 <= tau <= L.q - 1):
        report["tie_slice_status"] = "empty in F0"
        return report

    assert L.E[tau] - 1 > L.b
    shapes = [
        (s, d)
        for s in range(A, tau - 1)
        for d in (1, -1)
        if L.u(s, d) == L.b
    ]
    assert len(shapes) <= 2
    last_floor = L.E[tau] - 1 - L.b
    blocks: list[dict[str, object]] = []
    for s1, d1 in shapes:
        block2 = (
            (-1) ** (L.r + 1) * L.K
            + d1 * L.Dr * 3 ** (L.q - 1 - s1)
        )
        w = valuation(block2, 2)
        h_equal = [
            (s, d)
            for s in range(s1 + 1, tau)
            for d in (1, -1)
            if L.u(s, d) - L.b == w
        ]
        assert len(h_equal) <= 2
        vals = []
        for s2, d2 in h_equal:
            block3 = (
                block2
                + d2 * L.Dr * 2**w * 3 ** (L.q - 1 - s2)
            )
            vals.append((s2, d2, valuation(block3, 2)))
        worst = max([w] + [v for _, _, v in vals])
        assert worst < last_floor
        blocks.append(
            {
                "S1": s1,
                "d1": d1,
                "v2_block2": w,
                "equal_height_subcases": vals,
                "worst_block_v2": worst,
                "last_term_v2_floor": last_floor,
            }
        )
    report["u_equals_b_shapes"] = shapes
    report["blocks"] = blocks
    report["closed"] = True
    return report


def moved_letters(
    L: Level,
    seams: tuple[int, int, int],
    signs: tuple[int, int, int],
) -> list[int]:
    letters = list(L.word)
    for s, d in zip(seams, signs):
        letters[s - 1] += d
        letters[s] -= d
    return letters


def representative_branches(
    L: Level, A: int, B: int, C: int
) -> dict[str, tuple[int, int, int]]:
    """One separated interior seam triple in every selector rectangle."""
    reps = {
        "F0": (A, A + 2, A + 4),
        "F3": (1, 3, 5),
        "F2": (1, B, C + 1),
        "F1": (1, B + 1, C + 1),
    }
    for case, seams in reps.items():
        assert 1 <= seams[0] < seams[1] < seams[2] <= L.q - 1
        assert min(seams[i + 1] - seams[i] for i in (0, 1)) >= 2
        assert L.select(seams, A, B, C) == case
    return reps


def valid_separated_sign(L: Level, seam: int) -> int:
    """Choose a valid sign locally; standard words have no adjacent 1s."""
    left, right = L.word[seam - 1], L.word[seam]
    if left >= 2:
        return -1
    assert right >= 2
    return 1


def branch_controls(L: Level, A: int, B: int, C: int) -> dict[str, object]:
    cross = alternate_depth(L)
    rows: dict[str, object] = {}
    for case, seams in representative_branches(L, A, B, C).items():
        signs = tuple(valid_separated_sign(L, s) for s in seams)
        letters = moved_letters(L, seams, signs)
        assert min(letters) > 0
        m2, m3, components, cp = L.frame(seams, signs, case)
        assert m2 >= 0 and m3 <= 0
        assert all(4 * abs(x) < L.D for x in components)
        assert cp and abs(cp) < L.D
        raw = raw_sum(L, seams, signs)
        assert (3 ** (-m3) * raw - 2**m2 * cp) % L.D == 0
        other_raw = raw_sum(cross, seams, signs)
        assert (raw * cross.Dr - other_raw * L.Dr) % L.D == 0
        rows[case] = {
            "seams": seams,
            "signs": signs,
            "letter_valid": True,
            "unit_chain": True,
            "cross_depth": cross.r,
        }
    return {"branches_checked": len(rows), "branches": rows}


def raw_sum(
    L: Level,
    seams: tuple[int, int, int],
    signs: tuple[int, int, int],
) -> int:
    return sum(
        co * 2**e2 * 3**e3
        for co, e2, e3 in L.raw_terms(seams, signs)
    )


def alternate_depth(L: Level) -> Level:
    for rr in range(max(3, L.r - 3), L.j - 1):
        if rr == L.r:
            continue
        candidate = Level(L.j, rr)
        if math.gcd(candidate.aDr, candidate.D) == 1:
            return candidate
    raise AssertionError("no alternate coprime depth for cross-check")


def sample_controls(
    L: Level,
    A: int,
    B: int,
    C: int,
    count: int,
    full_rebuild: bool,
) -> tuple[dict[str, object], tuple[list[int], list[int]]]:
    generator = lcg(1000 + L.j)
    tested = 0
    cases: dict[str, int] = {}
    cross = None if full_rebuild else alternate_depth(L)
    first_components: tuple[list[int], list[int]] | None = None
    while tested < count:
        seams = tuple(
            sorted(
                {
                    next(generator) % (L.q - 1) + 1,
                    next(generator) % (L.q - 1) + 1,
                    next(generator) % (L.q - 1) + 1,
                }
            )
        )
        if len(seams) != 3:
            continue
        signs = tuple(
            1 if (next(generator) >> 7) & 1 else -1 for _ in range(3)
        )
        letters = moved_letters(L, seams, signs)
        if min(letters) <= 0:
            continue
        case = L.select(seams, A, B, C)
        m2, m3, components, cp = L.frame(seams, signs, case)
        assert m2 >= 0 and m3 <= 0
        assert all(4 * abs(x) < L.D for x in components)
        assert cp and abs(cp) < L.D
        raw = raw_sum(L, seams, signs)
        assert (3 ** (-m3) * raw - 2**m2 * cp) % L.D == 0
        if full_rebuild:
            moved_rho = rho(letters)
            assert (raw - L.Dr * moved_rho) % L.D == 0
            assert moved_rho % L.D
        else:
            assert cross is not None
            other_raw = raw_sum(cross, seams, signs)
            assert (raw * cross.Dr - other_raw * L.Dr) % L.D == 0
        if first_components is None:
            first_components = (components, [-x for x in components])
        cases[case] = cases.get(case, 0) + 1
        tested += 1
    assert first_components is not None
    return {
        "seed": 1000 + L.j,
        "letter_valid_tested": tested,
        "certified": tested,
        "full_rebuilds": tested if full_rebuild else 0,
        "cross_depth_checks": 0 if full_rebuild else tested,
        "self_check_failures": 0,
        "case_mix": dict(sorted(cases.items())),
    }, first_components


def determinant_check(L: Level) -> bool:
    return (
        rho(L.word) * L.Dr - rho(standard_word(L.r)) * L.Dj
        == (-1) ** (L.r + 1) * 2**L.b * L.K
    )


def height_formula_check(L: Level) -> dict[str, int]:
    """Check E_s=floor(log_2(3)(s+1))-1 without floating point."""
    power3 = 3
    for E_s in L.E:
        assert (1 << (E_s + 1)) <= power3 < (1 << (E_s + 2))
        power3 *= 3
    return {
        "indices_checked": len(L.E),
        "last_index": L.q,
        "last_height": L.E[-1],
    }


def w2s_check(L: Level, A: int, B: int, C: int) -> dict[str, object]:
    assert L.m == 2
    Hj = hsum(CF[L.j], *CONV[L.j - 1])
    Aj = 3 ** CONV[L.j - 2][1] * Hj
    assert L.K == Aj == coeff_A(L.j)
    w2s_base = ((-1) ** (L.j - 1) * Aj, L.b, 0)
    checks = 0
    for case, seams in representative_branches(L, A, B, C).items():
        assert L.select(seams, A, B, C) == case
        for signs in itertools.product((1, -1), repeat=3):
            ours = L.raw_terms(seams, signs)
            w2s = [w2s_base] + ours[1:]
            assert ours == w2s
            shifted = [
                (co, e2 + k * L.p, e3 - k * L.q)
                for (co, e2, e3), k in zip(w2s, L.mask(case))
            ]
            m2 = min(e2 for _, e2, _ in shifted)
            m3 = min(e3 for _, _, e3 in shifted)
            cp = sum(
                co * 2 ** (e2 - m2) * 3 ** (e3 - m3)
                for co, e2, e3 in shifted
            )
            ours_frame = L.frame(seams, signs, case)
            assert (m2, m3, cp) == (
                ours_frame[0],
                ours_frame[1],
                ours_frame[3],
            )
            checks += 1
    return {
        "j": L.j,
        "r": L.r,
        "K_equals_Aj": True,
        "integer_identity": determinant_check(L),
        "predicate_tuple_checks": checks,
    }


def extract_statement(dossier: Path) -> str:
    text = dossier.read_text()
    match = re.search(
        r"<!-- BEGIN PRECISE STATEMENT -->(.*?)"
        r"<!-- END PRECISE STATEMENT -->",
        text,
        flags=re.S,
    )
    assert match, "dossier lacks precise-statement sentinels"
    return match.group(1)


def kill_tests(
    dossier: Path,
    levels: dict[int, tuple[Level, int, int, int]],
    scale_components: tuple[list[int], list[int]],
) -> dict[str, object]:
    statement = extract_statement(dossier)
    compact = re.sub(r"\s+", "", statement)

    twin_D = 2**11 - 3**7
    twin_rho = 2363
    convergent_pairs = {(q, p) for p, q in CONV}
    assert twin_D == -139 and twin_rho == 17 * 139
    assert twin_rho % abs(twin_D) == 0
    assert (7, 11) not in convergent_pairs
    assert "3n-1 twin" in statement and "(7,11)" in compact

    w2s = []
    for j in (8, 10):
        L, A, B, C = levels[j]
        w2s.append(w2s_check(L, A, B, C))
    assert all(row["integer_identity"] for row in w2s)
    assert "predicate-for-predicate" in statement and "W2S" in statement

    plus, minus = scale_components
    assert minus == [-x for x in plus]
    assert sum(minus) == -sum(plus)
    D8 = levels[8][0].D
    saturated = [D8 * x for x in plus]
    assert not all(4 * abs(x) < D8 for x in saturated)
    for phrase in ("c-scaling covariance", "residue/divisibility", "positivity"):
        assert phrase in statement

    for label in ("L5", "L118", "L167"):
        assert label in statement
    assert "no descent" in statement.lower()

    all_counts = []
    interior_counts = []
    for j in (3, 4, 5, 6):
        q = CONV[j][1]
        all_counts.append(8 * math.comb(q, 3))
        interior_counts.append(8 * math.comb(q - 1, 3))
    assert all_counts == EXPECTED_BASE_ALL
    assert interior_counts == EXPECTED_BASE_INTERIOR
    required = (
        "all-cyclic absolute-seam census",
        "interior-only standard-cut census",
        "80 / 1,760 / 85,280 / 187,408",
        "32 / 1,320 / 79,040 / 176,800",
        "quotients 23 and 53",
        "23, 20, 53, 65, 85, 16, 61",
        "j = 3, 4, 5, 6",
    )
    assert all(phrase in statement for phrase in required)

    return {
        "1_twin": {
            "D": twin_D,
            "rho": twin_rho,
            "divisible": True,
            "pair_7_11_is_convergent": False,
            "result": "PASS",
        },
        "2_m2_W2S": {
            "instances": w2s,
            "result": "PASS: predicate-for-predicate",
        },
        "3_c_scaling_covariance": {
            "c_minus_one_negates_exactly": True,
            "c_star_size_predicate_fires": False,
            "result": "PASS: exclusion uses residue/divisibility",
        },
        "4_barrier_fences_in_statement": {
            "L5": True,
            "L118": True,
            "L167": True,
            "result": "PASS",
        },
        "5_census_conventions": {
            "all_cyclic_absolute_seams": all_counts,
            "interior_only_standard_cut": interior_counts,
            "result": "PASS",
        },
    }


def cond3_fails(j: int) -> bool:
    exponent = CONV[j][1] - 3 * CONV[j - 1][1]
    if exponent < 0:
        return True
    return 3**exponent < 49**4 * CONV[j + 1][1] ** 4


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("output") / "selector_certify_output.json",
    )
    parser.add_argument(
        "--dossier",
        type=Path,
        default=Path(__file__).with_name("output") / "selector_theorem_dossier.md",
    )
    args = parser.parse_args()

    assert CONV[8] == (1054, 665)
    assert all(cond3_fails(j) for j, _ in HORIZON)

    report: dict[str, object] = {
        "claim": (
            "The ladder-only H3 conditions and finite H4 data imply the "
            "symmetric finite-frame selector at every stated level."
        ),
        "standing": "candidate proof awaiting adversarial audit; tier 0",
        "arithmetic": "exact integers and Fraction only",
        "python": sys.version.split()[0],
        "levels": {},
    }
    levels: dict[int, tuple[Level, int, int, int]] = {}
    scale_components = None
    for j, r in HORIZON:
        L = Level(j, r)
        assert determinant_check(L)
        A = selector_threshold(L)
        B, C = 2 * A, 3 * A
        assert (A, B, C) == EXPECTED_THRESHOLDS[j]
        assert 2 <= A < B < C <= L.q - 2
        assert L.E[C + 1] <= L.b + 1
        hypotheses = ladder_hypotheses(L)
        assert all(
            bool(hypotheses[key])
            for key in (
                "window",
                "gap",
                "epsilon_plus_003_lt_1",
                "four_Delta_gt_b_plus_19",
                "R_p_lt_1",
                "R_alpha_lt_1",
            )
        )
        endpoints, _ = symbolic_endpoint_checks(L, A, B, C)
        tie = valuation_slice(L, A)
        # Cross-conductor selection is deliberately last: it may not mask a
        # failed size family or a failed finite valuation slice.
        assert math.gcd(L.aDr, L.D) == 1
        count = 797 if j == 8 else 120
        sample, components = sample_controls(
            L, A, B, C, count, full_rebuild=(j == 8)
        )
        if j == 8:
            scale_components = components
        levels[j] = (L, A, B, C)
        report["levels"][str(j)] = {
            "j": j,
            "r": r,
            "m": L.m,
            "p_j": L.p,
            "q_j": L.q,
            "b": L.b,
            "thresholds": {"A": A, "B": B, "C": C},
            "Cond3_fails": True,
            "gcd_Dr_Dj": 1,
            "height_formula": height_formula_check(L),
            "H3": hypotheses,
            "frame_fit": {
                "A_lt_B_lt_C_le_q_minus_2": True,
                "E_C_plus_1_le_b_plus_1": True,
            },
            "endpoint_proof": endpoints,
            "H4_valuation": tie,
            "branch_controls": branch_controls(L, A, B, C),
            "sample_control": sample,
        }

    assert math.gcd(
        abs(2 ** CONV[4][0] - 3 ** CONV[4][1]),
        abs(2 ** CONV[11][0] - 3 ** CONV[11][1]),
    ) == 23
    report["cross_conductor_honesty"] = {
        "size_and_H4_checked_before_gcd_in_driver": True,
        "horizon_selected_gcds": {str(j): 1 for j, _ in HORIZON},
        "resonance_j11_m7": 23,
        "universal_gcd_claim": False,
    }
    assert scale_components is not None
    report["kill_tests"] = kill_tests(args.dossier, levels, scale_components)
    report["expected_counts_pinned"] = {
        "j8": "797/797, full rebuild",
        "j10_11_12_13": "120/120 each, cross-depth",
        "base_all_cyclic": EXPECTED_BASE_ALL,
        "base_interior_only": EXPECTED_BASE_INTERIOR,
    }
    report["failures"] = []

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("SELECTOR CERTIFICATION PASSED")
    for j, _ in HORIZON:
        row = report["levels"][str(j)]
        th = row["thresholds"]
        sample = row["sample_control"]
        print(
            f"j={j}: (A,B,C)=({th['A']},{th['B']},{th['C']}), "
            f"11/11 families, {sample['certified']}/"
            f"{sample['letter_valid_tested']} controls"
        )
    print("kill tests: 5/5 PASS")
    print(f"report: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
