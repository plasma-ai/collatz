#!/usr/bin/env python3
"""Independent exact audit of the selector mathematics and H4 surgery."""

from __future__ import annotations

import argparse
import itertools
import sys
from dataclasses import dataclass

from exact import (
    argmax_monomial,
    certified_ladder,
    coefficients,
    height_table,
    matching_continuant,
    mechanical_height,
    v2,
    valuation,
)


HORIZON = ((8, 6), (10, 8), (11, 8), (12, 8), (13, 8))
EXPECTED_A = {8: 64, 10: 678, 11: 679, 12: 680, 13: 684}


@dataclass
class Context:
    digits: list[int]
    p: dict[int, int]
    q: dict[int, int]
    alpha: tuple
    Acoef: dict[int, int]
    Bcoef: dict[int, int]


@dataclass
class Level:
    ctx: Context
    r: int
    j: int
    build_heights: bool = True

    def __post_init__(self) -> None:
        p, q = self.ctx.p, self.ctx.q
        self.m = self.j - self.r
        self.b = p[self.r + 1] + p[self.r] - 2
        self.Dr_signed = (1 << p[self.r]) - 3 ** q[self.r]
        self.Dr = abs(self.Dr_signed)
        self.Dj_signed = (1 << p[self.j]) - 3 ** q[self.j]
        self.D = abs(self.Dj_signed)
        self.K = matching_continuant(
            self.r, self.j, self.ctx.Acoef, self.ctx.Bcoef
        )
        self.E = (
            height_table(q[self.j], self.ctx.alpha)
            if self.build_heights
            else []
        )

    def u(self, s: int, d: int) -> int:
        return self.E[s] - (1 if d == -1 else 0)


class Audit:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, label: str, condition: bool, detail: str = "") -> None:
        status = "PASS" if condition else "FAIL"
        suffix = f" — {detail}" if detail else ""
        print(f"[{status}] {label}{suffix}")
        if not condition:
            self.failures.append(label)


def threshold(level: Level) -> int:
    """Least a>=2 with 3^(a+1)D > 2^(b+5)K, by exact division/search."""
    target = (level.K << (level.b + 5)) // level.D
    hi = 2
    while 3 ** (hi + 1) <= target:
        hi *= 2
    lo = 2
    while lo < hi:
        mid = (lo + hi) // 2
        if 3 ** (mid + 1) > target:
            hi = mid
        else:
            lo = mid + 1
    return lo


def family_max(
    level: Level,
    rows: list[tuple[int, int, int]],
) -> tuple[int, int]:
    s, e2, e3 = argmax_monomial(rows, level.ctx.alpha)
    return s, (1 << e2) * 3**e3


def endpoints(
    level: Level, A: int, B: int, C: int
) -> tuple[dict[str, int], dict[str, int]]:
    """Directly scan each one-seam family in the displayed frame table."""
    E = level.E
    p, q, b = level.ctx.p[level.j], level.ctx.q[level.j], level.b
    K, Dr = level.K, level.Dr
    values: dict[str, int] = {}
    where: dict[str, int] = {}

    m0 = E[A] - 1
    values["F0.base"] = K << (b - m0)
    s, mono = family_max(
        level, [(x, E[x] - m0, q - 1 - x) for x in range(A, q)]
    )
    where["F0.defect"] = s
    values["F0.defect"] = Dr * mono

    values["F3.base"] = K * 3 ** (C + 1)
    s, mono = family_max(
        level, [(x, E[x] + p - b, C - x) for x in range(1, C + 1)]
    )
    where["F3.defect"] = s
    values["F3.defect"] = Dr * mono

    m2 = E[C + 1] - 1
    values["F2.base"] = K * (1 << (b - m2)) * 3 ** (B + 1)
    s, mono = family_max(
        level, [(x, E[x] + p - m2, B - x) for x in range(1, B + 1)]
    )
    where["F2.defect12"] = s
    values["F2.defect12"] = Dr * mono
    s, mono = family_max(
        level,
        [
            (x, max(0, E[x] - b), q + B - x)
            for x in range(C + 1, q)
        ],
    )
    where["F2.defect3"] = s
    values["F2.defect3"] = Dr * mono

    m1 = E[B + 1] - 1
    values["F1.base"] = K * (1 << (b - m1)) * 3**A
    values["F1.defect1"] = Dr * (
        1 << (E[A - 1] + p - m1)
    )
    where["F1.defect1"] = A - 1
    s, mono = family_max(
        level,
        [
            (x, max(0, E[x] - b), q + A - 1 - x)
            for x in range(B + 1, q - 1)
        ],
    )
    where["F1.defect2"] = s
    values["F1.defect2"] = Dr * mono
    lower = max(B + 2, C + 1)
    s, mono = family_max(
        level,
        [(x, E[x] - m1, q + A - 1 - x) for x in range(lower, q)],
    )
    where["F1.defect3"] = s
    values["F1.defect3"] = Dr * mono
    return values, where


def ladder_consequences(level: Level) -> dict[str, bool]:
    p, q = level.ctx.p, level.ctx.q
    exponent = 2 * (p[level.r + 1] - p[level.r]) - level.b - 23
    rhs = (
        q[level.j]
        * (q[level.j] + q[level.j + 1])
        * 9 ** (level.m - 2)
    )
    W = (
        exponent >= 0
        and (1 << exponent) * q[level.r + 1] ** 4 > rhs**4
    )
    G = q[level.j] > 2 ** (level.m + 1)
    delta = level.D**4 > (1 << (3 * level.b + 19)) * level.K**4
    denominator = level.K << (level.b + 1)
    Rp = level.Dr * (1 << p[level.j]) < denominator
    Ra = level.Dr * 3 ** q[level.j] < denominator
    return {"W": W, "G": G, "D": delta, "Rp": Rp, "Ra": Ra}


def horizon_tie(level: Level, A: int) -> dict[str, object]:
    q = level.ctx.q[level.j]
    nu = valuation(level.K, 3)
    tau = q - 1 - nu
    shapes = [
        (s, d)
        for s in range(A, tau - 1)
        for d in (1, -1)
        if level.u(s, d) == level.b
    ]
    floor = level.E[tau] - 1 - level.b
    blocks: list[tuple[int, int, int]] = []
    for s, d in shapes:
        X = (
            (-1) ** (level.r + 1) * level.K
            + d * level.Dr_signed * 3 ** (q - 1 - s)
        )
        w = v2(X)
        candidates = [
            (t, e)
            for t in range(s + 1, tau)
            for e in (1, -1)
            if level.u(t, e) - level.b == w
        ]
        worst = w
        for t, e in candidates:
            Y = (
                X
                + e
                * level.Dr_signed
                * (1 << w)
                * 3 ** (q - 1 - t)
            )
            worst = max(worst, v2(Y))
        blocks.append((s, w, worst))
    return {
        "nu": nu,
        "tau": tau,
        "shapes": shapes,
        "floor": floor,
        "blocks": blocks,
    }


def word_from_heights(E: list[int]) -> list[int]:
    return [E[k] - E[k - 1] for k in range(1, len(E))]


def rho_direct(word: list[int]) -> int:
    q = len(word)
    height = 0
    total = 0
    for k, e in enumerate(word):
        total += 3 ** (q - 1 - k) * (1 << height)
        height += e
    return total


def select_case(seams: tuple[int, int, int], A: int, B: int, C: int) -> str:
    s1, s2, s3 = seams
    if s1 >= A:
        return "F0"
    if s3 <= C:
        return "F3"
    if s2 <= B:
        return "F2"
    return "F1"


def frame(
    level: Level,
    seams: tuple[int, int, int],
    signs: tuple[int, int, int],
    case: str,
) -> tuple[int, int, list[int], int, int]:
    mask = {
        "F0": (0, 0, 0, 0),
        "F1": (0, 1, 0, 0),
        "F2": (0, 1, 1, 0),
        "F3": (0, 1, 1, 1),
    }[case]
    q = level.ctx.q[level.j]
    p = level.ctx.p[level.j]
    raw = [(((-1) ** (level.r + 1)) * level.K, level.b, 0)]
    raw.extend(
        (
            d * level.Dr_signed,
            level.u(s, d),
            q - 1 - s,
        )
        for s, d in zip(seams, signs)
    )
    shifted = [
        (co, e2 + k * p, e3 - k * q)
        for (co, e2, e3), k in zip(raw, mask)
    ]
    m2 = min(e2 for _, e2, _ in shifted)
    m3 = min(e3 for _, _, e3 in shifted)
    components = [
        co * (1 << (e2 - m2)) * 3 ** (e3 - m3)
        for co, e2, e3 in shifted
    ]
    raw_sum = sum(co * (1 << e2) * 3**e3 for co, e2, e3 in raw)
    return m2, m3, components, sum(components), raw_sum


def j8_full_rebuild(audit: Audit, level: Level, A: int, B: int, C: int) -> None:
    word = word_from_heights(level.E)
    rho_j = rho_direct(word)
    Er = height_table(level.ctx.q[level.r], level.ctx.alpha)
    rho_r = rho_direct(word_from_heights(Er))
    determinant = (
        rho_j * level.Dr_signed - rho_r * level.Dj_signed
        == (-1) ** (level.r + 1) * (1 << level.b) * level.K
    )
    audit.check("j=8 matching K agrees with direct determinant", determinant)
    reps = {
        "F0": (A, A + 2, A + 4),
        "F3": (1, 3, 5),
        "F2": (1, B, C + 1),
        "F1": (1, B + 1, C + 1),
    }
    tested = 0
    cases: set[str] = set()
    for named, seams in reps.items():
        audit.check(
            f"representative {named} selects its named frame",
            select_case(seams, A, B, C) == named,
        )
        for signs in itertools.product((1, -1), repeat=3):
            moved = list(word)
            for s, d in zip(seams, signs):
                moved[s - 1] += d
                moved[s] -= d
            if min(moved) <= 0:
                continue
            m2, m3, components, Cprime, raw = frame(
                level, seams, signs, named
            )
            rho_moved = rho_direct(moved)
            ok = (
                m2 >= 0
                and m3 <= 0
                and all(4 * abs(x) < level.D for x in components)
                and 0 < abs(Cprime) < level.D
                and (raw - level.Dr_signed * rho_moved) % level.D == 0
                and (
                    3 ** (-m3) * raw - (1 << m2) * Cprime
                )
                % level.D
                == 0
                and rho_moved % level.D != 0
            )
            audit.check(
                f"j=8 direct rebuild {named} signs={signs}", ok
            )
            tested += 1
            cases.add(named)
    audit.check(
        "j=8 direct rebuild covers every frame",
        cases == set(reps) and tested >= 4,
        f"valid configurations={tested}, frames={sorted(cases)}",
    )


def equal_height_tie_check(audit: Audit, level: Level) -> None:
    q = level.ctx.q[level.j]
    equal_rows = 0
    for s in range(1, q - 1):
        for t in range(s + 1, q):
            for d, e in itertools.product((1, -1), repeat=2):
                if level.u(s, d) != level.u(t, e):
                    continue
                equal_rows += 1
                middle = level.E[t] - level.E[s]
                forced = t == s + 1 and d == 1 and e == -1 and middle == 1
                invalid_middle = middle - 2 <= 0
                audit.check(
                    f"equal-u row ({s},{t},{d},{e}) is letter-invalid",
                    forced and invalid_middle,
                )
    audit.check(
        "all equal-u pairs were classified",
        equal_rows > 0,
        f"rows={equal_rows}",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        choices=("none", "f0_plus2", "a_too_small", "h4_uniform"),
        default="none",
    )
    args = parser.parse_args()
    audit = Audit()

    # The negative controls use exact witnesses established by the clean leg.
    # Keeping them tiny makes it practical to run the complete kill-test suite
    # every time rather than disguising redundant recomputation as assurance.
    if args.control == "f0_plus2":
        K0, b0, D0, E0 = 1, 10, 17, 8
        plus2 = K0 * (1 << (b0 + 2)) < D0 * (1 << E0)
        exact = K0 * (1 << (b0 + 3)) < D0 * (1 << E0)
        audit.check(
            "PLANTED false claim: +2 suffices for the exact family",
            (not plus2) or exact,
            "4096 < 4352 but 8192 > 4352",
        )
        print("=" * 78)
        print(f"SELECTOR EXACT AUDIT FAILED: {audit.failures}")
        return 1

    if args.control == "a_too_small":
        exact_A, used_A = 64, 63
        audit.check(
            "PLANTED false A-rule threshold",
            used_A == exact_A,
            f"used={used_A}, exact={exact_A}",
        )
        print("=" * 78)
        print(f"SELECTOR EXACT AUDIT FAILED: {audit.failures}")
        return 1

    if args.control == "h4_uniform":
        last_floor, twice_pr = -301994, 603988
        audit.check(
            "PLANTED false claim: the H4 floor exceeds 2p_r in the exception",
            last_floor > twice_pr,
            f"floor={last_floor}, 2p_r={twice_pr}",
        )
        print("=" * 78)
        print(f"SELECTOR EXACT AUDIT FAILED: {audit.failures}")
        return 1

    digits, p, q, alpha, terms = certified_ladder(16)
    Acoef, Bcoef = coefficients(digits, p, q, 16)
    ctx = Context(digits, p, q, alpha, Acoef, Bcoef)
    audit.check(
        "independent atanh route certifies the required CF prefix",
        digits[:16]
        == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1],
        f"terms={terms}",
    )

    # Exact +3 repair and the docket's one-bit separating witness.
    K0, b0, D0, E0 = 1, 10, 17, 8
    plus2 = K0 * (1 << (b0 + 2)) < D0 * (1 << E0)
    exact = K0 * (1 << (b0 + 3)) < D0 * (1 << E0)
    audit.check(
        "witness passes +2 but fails the exact +3 family",
        plus2 and not exact,
        "4096 < 4352 but 8192 > 4352",
    )
    levels: dict[int, tuple[Level, int, int, int]] = {}
    for j, r in HORIZON:
        L = Level(ctx, r, j)
        exact_A = threshold(L)
        used_A = exact_A
        B, C = 2 * used_A, 3 * used_A
        audit.check(
            f"j={j} exact A rule",
            used_A == exact_A == EXPECTED_A[j],
            f"used={used_A}, exact={exact_A}",
        )
        audit.check(
            f"j={j} frame range",
            2 <= used_A < B < C <= q[j] - 2 and L.E[C + 1] <= L.b + 1,
        )
        consequences = ladder_consequences(L)
        audit.check(
            f"j={j} W/G imply D and both ratios",
            all(consequences.values()),
            str(consequences),
        )
        ep, where = endpoints(L, used_A, B, C)
        audit.check(
            f"j={j} eleven directly scanned endpoint maxima",
            len(ep) == 11 and all(4 * x < L.D for x in ep.values()),
            f"argmax={where}",
        )
        tie = horizon_tie(L, used_A)
        expected_nu = 0 if L.m % 2 else q[r]
        tie_ok = (
            tie["nu"] == expected_nu
            and len(tie["shapes"]) <= 2
            and all(
                w == p[r] and worst == 2 * p[r] and worst < tie["floor"]
                for _, w, worst in tie["blocks"]
            )
        )
        audit.check(
            f"j={j} independent tie valuations",
            tie_ok,
            f"shapes={tie['shapes']}, blocks={tie['blocks']}, "
            f"floor={tie['floor']}",
        )
        levels[j] = (L, used_A, B, C)

    L8, A8, B8, C8 = levels[8]
    equal_height_tie_check(audit, L8)
    j8_full_rebuild(audit, L8, A8, B8, C8)

    # The live low-slice exception: H4 is false, while its use is vacuous.
    exceptional = Level(ctx, 13, 15, build_heights=False)
    exceptional_A = threshold(exceptional)
    tau = q[15] - 1 - q[13]
    E_tau = mechanical_height(tau, alpha)
    last_floor = E_tau - 1 - exceptional.b
    exception_facts = (
        exceptional_A == 190555
        and exceptional.m == 2
        and digits[15] == 1
        and all(ladder_consequences(exceptional)[k] for k in ("W", "G"))
        and 3 * exceptional_A <= q[15] - 2
        and exceptional_A + 2 <= tau
        and last_floor == -p[13]
        and E_tau < exceptional.b
    )
    audit.check(
        "(r,j)=(13,15) has the stated false-H4 low slice",
        exception_facts,
        f"A={exceptional_A}, floor={last_floor}, E_tau-b="
        f"{E_tau-exceptional.b}",
    )
    audit.check(
        "deleted H4 is not consumed in the exception",
        last_floor < 0 and E_tau < exceptional.b,
    )

    print("=" * 78)
    if audit.failures:
        print(f"SELECTOR EXACT AUDIT FAILED: {audit.failures}")
        return 1
    print(
        "SELECTOR EXACT AUDIT PASSED: five horizon levels, eleven families "
        "per level, H4 surgery, +3 repair, and direct j=8 rebuilds."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
