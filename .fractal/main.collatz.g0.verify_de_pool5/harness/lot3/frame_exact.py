#!/usr/bin/env python3
"""Independent exact audit of the j=8 and horizon frame mathematics."""

from __future__ import annotations

import argparse
import itertools
import sys
from dataclasses import dataclass

from exact import (
    certified_ladder,
    coefficients,
    height_table,
    matching_continuant,
    monomial_gt,
    v2,
    valuation,
)


EXPECTED_CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1]
HORIZON_THRESHOLDS = {
    10: (678, 1354, 14909, 15587),
    11: (679, 1357, 14906, 15585),
    12: (679, 1358, 14906, 15585),
    13: (683, 1366, 14898, 15581),
}


class Audit:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, label: str, ok: bool, detail: str = "") -> None:
        print(f"[{'PASS' if ok else 'FAIL'}] {label}"
              + (f" — {detail}" if detail else ""))
        if not ok:
            self.failures.append(label)


@dataclass
class Context:
    digits: list[int]
    p: dict[int, int]
    q: dict[int, int]
    alpha: tuple
    Acoef: dict[int, int]
    Bcoef: dict[int, int]


def better(
    left: tuple[int, int, int],
    right: tuple[int, int, int],
    alpha: tuple,
) -> bool:
    return monomial_gt((left[1], left[2]), (right[1], right[2]), alpha)


def prefix_max(rows: list[tuple[int, int, int]], alpha: tuple):
    out = [None] * len(rows)
    best = None
    for s in range(1, len(rows)):
        row = rows[s]
        if row is None:
            continue
        if best is None or better(row, best, alpha):
            best = row
        out[s] = best
    return out


def suffix_max(
    rows: list[tuple[int, int, int]], alpha: tuple, last: int
):
    out = [None] * len(rows)
    best = None
    for s in range(last, 0, -1):
        row = rows[s]
        if row is None:
            continue
        if best is None or better(row, best, alpha):
            best = row
        out[s] = best
    return out


@dataclass
class Level:
    ctx: Context
    r: int
    j: int

    def __post_init__(self) -> None:
        p, q = self.ctx.p, self.ctx.q
        self.p = p[self.j]
        self.q = q[self.j]
        self.pr = p[self.r]
        self.qr = q[self.r]
        self.m = self.j - self.r
        self.b = p[self.r + 1] + p[self.r] - 2
        self.Dr_signed = (1 << self.pr) - 3**self.qr
        self.Dr = abs(self.Dr_signed)
        self.Dj_signed = (1 << self.p) - 3**self.q
        self.D = abs(self.Dj_signed)
        self.K = matching_continuant(
            self.r, self.j, self.ctx.Acoef, self.ctx.Bcoef
        )
        self.E = height_table(self.q, self.ctx.alpha)
        self.word = [
            self.E[s] - self.E[s - 1] for s in range(1, self.q + 1)
        ]
        R = [None] + [
            (s, self.E[s], -s) for s in range(1, self.q)
        ]
        G = [None] + [
            (s, max(0, self.E[s] - self.b), -s)
            for s in range(1, self.q)
        ]
        self.pref_R = prefix_max(R, self.ctx.alpha)
        self.suff_R = suffix_max(R, self.ctx.alpha, self.q - 1)
        self.suff_G = suffix_max(G, self.ctx.alpha, self.q - 1)
        self.suff_G_qm2 = suffix_max(G, self.ctx.alpha, self.q - 2)

    def mono(self, row: tuple[int, int, int], add2=0, add3=0) -> int:
        e2 = row[1] + add2
        e3 = row[2] + add3
        if e2 < 0 or e3 < 0:
            raise ArithmeticError(f"negative displayed exponent ({e2},{e3})")
        return (1 << e2) * 3**e3

    def f0(self, A: int) -> dict[str, tuple[int, int]]:
        m0 = min(self.b, self.E[A] - 1)
        row = self.suff_R[A]
        return {
            "F0.base": (self.K << (self.b - m0), A),
            "F0.defect": (
                self.Dr * self.mono(row, add2=-m0, add3=self.q - 1),
                row[0],
            ),
        }

    def f3(self, C: int) -> dict[str, tuple[int, int]]:
        row = self.pref_R[C]
        return {
            "F3.base": (self.K * 3 ** (C + 1), C),
            "F3.defect": (
                self.Dr
                * self.mono(row, add2=self.p - self.b, add3=C),
                row[0],
            ),
        }

    def f2(self, B: int, C: int) -> dict[str, tuple[int, int]]:
        m2 = min(self.b, self.E[C + 1] - 1)
        row12 = self.pref_R[B]
        row3 = self.suff_G[C + 1]
        return {
            "F2.base": (
                self.K * (1 << (self.b - m2)) * 3 ** (B + 1),
                B,
            ),
            "F2.defect12": (
                self.Dr
                * self.mono(
                    row12, add2=self.p - m2, add3=B
                ),
                row12[0],
            ),
            "F2.defect3": (
                self.Dr * self.mono(row3, add3=self.q + B),
                row3[0],
            ),
        }

    def f1(self, A: int, B: int, C: int) -> dict[str, tuple[int, int]]:
        m1 = min(self.b, self.E[B + 1] - 1)
        row2 = self.suff_G_qm2[B + 1]
        lo3 = max(B + 2, C + 1)
        row3 = self.suff_R[lo3]
        return {
            "F1.base": (
                self.K * (1 << (self.b - m1)) * 3**A,
                A - 1,
            ),
            "F1.defect1": (
                self.Dr << (self.E[A - 1] + self.p - m1),
                A - 1,
            ),
            "F1.defect2": (
                self.Dr
                * self.mono(row2, add3=self.q + A - 1),
                row2[0],
            ),
            "F1.defect3": (
                self.Dr
                * self.mono(
                    row3, add2=-m1, add3=self.q + A - 1
                ),
                row3[0],
            ),
        }

    def endpoints(self, A: int, B: int, C: int):
        return (
            self.f0(A) | self.f3(C) | self.f2(B, C) | self.f1(A, B, C)
        )

    def clears(self, rows: dict[str, tuple[int, int]]) -> bool:
        return all(4 * value < self.D for value, _ in rows.values())

    def case_clears(self, case: str, A: int, B: int, C: int) -> bool:
        rows = {
            "F0": self.f0(A),
            "F1": self.f1(A, B, C),
            "F2": self.f2(B, C),
            "F3": self.f3(C),
        }[case]
        return self.clears(rows)

    def u(self, s: int, d: int) -> int:
        return self.E[s] - (1 if d == -1 else 0)


def first_true(lo: int, hi: int, predicate) -> int:
    if not predicate(hi):
        raise AssertionError("monotone predicate never became true")
    while lo < hi:
        mid = (lo + hi) // 2
        if predicate(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def last_true(lo: int, hi: int, predicate) -> int:
    if not predicate(lo):
        raise AssertionError("monotone predicate was false at lower edge")
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if predicate(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def derive_thresholds(L: Level) -> tuple[int, int, int, int]:
    A = first_true(2, L.q - 4, lambda x: L.clears(L.f0(x)))
    C = last_true(A + 1, L.q - 2, lambda x: L.clears(L.f3(x)))
    Bmax = last_true(A, C - 1, lambda x: L.clears(L.f2(x, C)))
    Bmin = first_true(
        A, C - 1, lambda x: L.clears(L.f1(A, x, C))
    )
    return A, Bmin, Bmax, C


def exact_ratio_gt(L: Level, s: int, t: int) -> bool:
    return (
        (1 << L.E[s]) * 3**t
        > (1 << L.E[t]) * 3**s
    )


def lemma_r_checks(audit: Audit, levels: list[Level], mutate: bool) -> None:
    disagreements = []
    checked = 0
    for L in levels:
        pairs: set[tuple[int, int]] = set()
        anchors = [
            1,
            2,
            min(64, L.q - 1),
            min(683, L.q - 1),
            min(8132, L.q - 1),
            min(15581, L.q - 1),
            L.q - 2,
            L.q - 1,
        ]
        anchors = sorted(set(x for x in anchors if 1 <= x < L.q))
        for i, t in enumerate(anchors):
            for s in anchors[i + 1 :]:
                pairs.add((t, s))
        x = 1000 + L.j
        while len(pairs) < 160:
            x = (1664525 * x + 1013904223) & 0xFFFFFFFF
            t = x % (L.q - 1) + 1
            x = (1664525 * x + 1013904223) & 0xFFFFFFFF
            s = x % (L.q - 1) + 1
            if t != s:
                pairs.add(tuple(sorted((t, s))))
        slope_p = L.p + (L.q if mutate else 0)
        for t, s in sorted(pairs):
            integer_test = (
                (L.E[s] - L.E[t]) * L.q
                > (s - t) * slope_p
            )
            exact_test = exact_ratio_gt(L, s, t)
            if integer_test != exact_test:
                disagreements.append((L.j, t, s, integer_test, exact_test))
            checked += 1
    audit.check(
        "Lemma R integer comparison agrees with direct exact powers",
        not disagreements,
        (
            f"{checked} pairs"
            if not disagreements
            else f"first witness={disagreements[0]}"
        ),
    )


def tie_data(L: Level, A: int) -> dict[str, object]:
    nu = valuation(L.K, 3)
    tau = L.q - 1 - nu
    shapes = [
        (s, d)
        for s in range(A, tau - 1)
        for d in (1, -1)
        if L.u(s, d) == L.b
    ]
    floor = L.E[tau] - 1 - L.b
    blocks = []
    for s, d in shapes:
        X = (
            (-1) ** (L.r + 1) * L.K
            + d * L.Dr_signed * 3 ** (L.q - 1 - s)
        )
        w = v2(X)
        candidates = [
            (t, e)
            for t in range(s + 1, tau)
            for e in (1, -1)
            if L.u(t, e) - L.b == w
        ]
        worst = w
        for t, e in candidates:
            Y = X + e * L.Dr_signed * (1 << w) * 3 ** (L.q - 1 - t)
            worst = max(worst, v2(Y))
        blocks.append((s, d, w, worst, candidates))
    return {
        "nu": nu,
        "tau": tau,
        "shapes": shapes,
        "floor": floor,
        "blocks": blocks,
    }


def valid_move(L: Level, seams, signs) -> bool:
    delta: dict[int, int] = {}
    for s, d in zip(seams, signs):
        delta[s] = delta.get(s, 0) + d
        delta[s + 1] = delta.get(s + 1, 0) - d
    return all(L.word[i - 1] + amount > 0 for i, amount in delta.items())


def j8_even_census(L: Level) -> tuple[int, int]:
    tau = 611
    potential = 0
    valid = 0
    for s1 in range(64, tau - 1):
        for s2 in range(s1 + 1, tau):
            for d1, d2 in itertools.product((1, -1), repeat=2):
                floor_u3 = L.E[tau] - 1
                vals = [L.b, L.u(s1, d1), L.u(s2, d2), floor_u3]
                if sum(x == min(vals) for x in vals) % 2:
                    continue
                potential += 1
                for d3 in (1, -1):
                    seams = (s1, s2, tau)
                    signs = (d1, d2, d3)
                    if not valid_move(L, seams, signs):
                        continue
                    actual = [
                        L.b,
                        L.u(s1, d1),
                        L.u(s2, d2),
                        L.u(tau, d3),
                    ]
                    if sum(x == min(actual) for x in actual) % 2 == 0:
                        valid += 1
    return potential, valid


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        choices=(
            "j8_A_63",
            "horizon_A_682",
            "valuation_cap_p8",
            "lemma_R_slope_plus_one",
        ),
    )
    args = parser.parse_args()
    audit = Audit()

    digits, p, q, alpha, terms = certified_ladder(14)
    Acoef, Bcoef = coefficients(digits, p, q, 14)
    ctx = Context(digits, p, q, alpha, Acoef, Bcoef)
    audit.check(
        "certified CF prefix",
        digits[:14] == EXPECTED_CF,
        f"14 digits, atanh terms={terms}",
    )
    audit.check(
        "certified mechanical ladder constants",
        (p[8], q[8], p[13], q[13])
        == (1054, 665, 301994, 190537),
    )

    j8 = Level(ctx, 6, 8)
    horizon = [Level(ctx, 8, j) for j in (10, 11, 12, 13)]
    audit.check(
        "all mechanical words have letters 1 or 2",
        all(set(L.word) == {1, 2} for L in [j8, *horizon]),
    )

    j8_A = 63 if args.control == "j8_A_63" else 64
    j8_rows = j8.endpoints(j8_A, 229, 293)
    audit.check(
        f"j=8 threshold triple ({j8_A},229,293) clears all 11 families",
        j8.clears(j8_rows),
        (
            "first failing family="
            + str(
                next(
                    (
                        (name, where, (4 * value - j8.D).bit_length())
                        for name, (value, where) in j8_rows.items()
                        if 4 * value >= j8.D
                    ),
                    None,
                )
            )
        ),
    )
    if args.control == "j8_A_63":
        seams = (63, 100, 200)
        signs = (-1, -1, -1)
        false_base = j8.f0(63)["F0.base"][0]
        audit.check(
            "j=8 A=63 has an exact letter-valid counterconfiguration",
            (
                [j8.word[s - 1] for s in seams] == [2, 2, 2]
                and valid_move(j8, seams, signs)
                and j8.E[63] == 100
                and false_base == j8.K << 468
                and 4 * false_base > j8.D
            ),
            (
                "seams=(63,100,200), signs=(-1,-1,-1), "
                "letters=(2,2,2), E63=100, "
                "base=K*2^468, 4*base>|D8|"
            ),
        )
    expected_j8 = {
        "F0": j8.K * 2**466,
        "F1": j8.K * 2**203 * 3**64,
        "F2": j8.K * 2**102 * 3**230,
        "F3": j8.K * 3**294,
    }
    got_j8 = {
        case: max(
            value
            for name, (value, _) in j8_rows.items()
            if name.startswith(case)
        )
        for case in ("F0", "F1", "F2", "F3")
    }
    if j8_A == 64:
        audit.check(
            "j=8 four worst endpoints reproduce exactly",
            got_j8 == expected_j8,
            str({k: v.bit_length() - 1 for k, v in got_j8.items()}),
        )
    audit.check(
        "j=8 endpoint-row census",
        (599, 291, 84588, 27342)
        == (
            j8.q - 2 - 64,
            293 - 2,
            sum(j8.q - max(294, s2 + 1) for s2 in range(2, 230)),
            sum((j8.q - 1) - max(230, s1 + 1) for s1 in range(1, 64)),
        ),
    )

    derived = {L.j: derive_thresholds(L) for L in horizon}
    audit.check(
        "per-level threshold boxes reproduce",
        derived == HORIZON_THRESHOLDS,
        str(derived),
    )
    shared_A = 682 if args.control == "horizon_A_682" else 683
    shared = (shared_A, 8132, 15581)
    shared_failures = []
    for L in horizon:
        rows = L.endpoints(*shared)
        for name, (value, where) in rows.items():
            if 4 * value >= L.D:
                shared_failures.append(
                    (L.j, name, where, (4 * value - L.D).bit_length())
                )
    audit.check(
        f"shared horizon triple {shared} clears all levels/families",
        not shared_failures,
        (
            "44 exact inequalities"
            if not shared_failures
            else f"first witness={shared_failures[0]}"
        ),
    )

    lemma_r_checks(
        audit,
        [j8, *horizon],
        args.control == "lemma_R_slope_plus_one",
    )

    j8_tie = tie_data(j8, 64)
    audit.check(
        "j=8 valuation constants and tie block",
        (
            j8_tie["nu"],
            j8_tie["tau"],
            j8_tie["shapes"],
            [
                (row[2], row[3])
                for row in j8_tie["blocks"]
            ],
            j8_tie["floor"],
        )
        == (53, 611, [(358, -1)], [(84, 168)], 400),
        str(j8_tie),
    )
    potential, valid = j8_even_census(j8)
    audit.check(
        "j=8 exceptional-slice census",
        (potential, valid) == (626, 297),
        f"potential={potential}, letter-valid-even={valid}",
    )

    expected_ties = {
        10: (665, 31201, 23672),
        11: (0, 79334, 99961),
        12: (665, 110536, 149415),
        13: (0, 190536, 276212),
    }
    tie_failures = []
    for L in horizon:
        td = tie_data(L, 683)
        blocks = td["blocks"]
        if (
            (td["nu"], td["tau"], td["floor"])
            != expected_ties[L.j]
            or td["shapes"] != [(16265, -1)]
            or [(row[2], row[3]) for row in blocks] != [(1054, 2108)]
            or not all(row[3] < td["floor"] for row in blocks)
        ):
            tie_failures.append((L.j, td))
        if args.control == "valuation_cap_p8":
            if not all(row[3] < p[8] for row in blocks):
                tie_failures.append(
                    (L.j, f"false cap fails: 2108 is not < p8={p[8]}")
                )
    audit.check(
        "horizon valuation witnesses are level-free where claimed",
        not tie_failures,
        "p8/2p8 block law and four exact last-term floors"
        if not tie_failures
        else f"first witness={tie_failures[0]}",
    )

    if audit.failures:
        print(f"FRAME EXACT FAILED: {audit.failures}")
        return 1
    print(
        "FRAME EXACT PASSED: j=8 and four horizon levels; "
        "thresholds, Lemmas E/R/V, and exact tie data reproduced."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
