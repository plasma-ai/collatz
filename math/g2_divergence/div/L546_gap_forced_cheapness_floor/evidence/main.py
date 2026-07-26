#!/usr/bin/env python3
"""Fresh exact evidence for the L546 gap-forced cheapness floor.

The default run exhausts every odd starting point in B_j for 1 <= j <= 17.
For every first-step down-exit it follows the odd Syracuse orbit until its
first crossing back to B_j or absorption at 1.  Every returned window is
checked with exact integer/Fraction arithmetic:

* the iterated affine transfer and the carry formula;
* every trailing-valuation inequality used in the carry-capacity proof;
* c_w / 2^E <= (3/2)^g - 1;
* the forced first-step depth and its sharpened carry ceilings;
* the exact general-D master inequality;
* (3/2)^g > (4/3)2^(j-1)+3 on every D >= 2 window;
* D < 2 whenever 10000 g <= 17095 (j-1);
* the excess identity 2^D = (x_0/x_g) prod (1 + 1/(3 x_i)) of clause (d),
  its pointwise pin, the run-mass criterion of clause (e), and the
  geometric floor and sharpened gap bound of clause (f).

It also checks the two exact integer-power certificates for
1.7095 < 1/(log2(3)-1) < 1.7096 and reports convention counts.  Through j=17
the D >= 2 antecedent has no member, while exactly 375 windows lie above the
consequent gap floor: the two populations must not be conflated.  The script
checks that split and reports the minimum g/(j-1) on the above-floor survivor
set, carefully not as D >= 2 sharpness.

``--quick`` truncates at j=14.  ``--full`` extends the census through j=23
(no per-window clause checks there: D >= 2 emptiness, the global excess
maximum, and the total count backing the statement's fences) and overrides
``--quick``.  Expected runtime is a few seconds for the default run and a few
minutes for ``--full``, on one worker.  Exit 0 means only that these finite
exact checks pass; it is not an independent verification of the theorem.
"""

from __future__ import annotations

import sys
import time
from dataclasses import dataclass
from fractions import Fraction

from tools import Checker, evidence_parser

from util.excess_identity import (
    IdentityError,
    clause_a_gap_floor,
    identity_gap_floor,
    inspect_identity,
    ln2_lower_bound,
)


STEP_CAP = 100_000


class EvidenceError(RuntimeError):
    """A falsifying window or an incomplete finite enumeration."""


def require(condition: bool, detail: str) -> None:
    """An optimization-immune check used inside exhaustive loops."""
    if not condition:
        raise EvidenceError(detail)


def v2(n: int) -> int:
    require(n > 0, f"v2 received nonpositive n={n}")
    return (n & -n).bit_length() - 1


def syracuse_step(x: int) -> tuple[int, int]:
    require(x > 0 and x % 2 == 1, f"Syracuse input is not positive odd: {x}")
    y = 3 * x + 1
    valuation = v2(y)
    require(valuation >= 1, f"odd input {x} produced valuation {valuation}")
    return y >> valuation, valuation


@dataclass(frozen=True)
class Window:
    j: int
    x0: int
    xg: int
    word: tuple[int, ...]

    @property
    def g(self) -> int:
        return len(self.word)

    @property
    def E(self) -> int:
        return sum(self.word)


def iter_returned_windows(j: int):
    """Yield L341-convention returned down-windows at one level."""
    lo, hi = 1 << j, 1 << (j + 1)

    for x0 in range(lo + 1, hi, 2):
        y, valuation = syracuse_step(x0)
        if y >= lo:
            continue

        word = [valuation]
        for steps_after_exit in range(STEP_CAP + 1):
            if y == 1:
                break
            if y >= lo:
                require(
                    y < hi,
                    f"first crossing skips B_{j}: x0={x0}, crossing={y}",
                )
                yield Window(j=j, x0=x0, xg=y, word=tuple(word))
                break
            require(
                steps_after_exit < STEP_CAP,
                f"step cap reached: j={j}, x0={x0}, current={y}",
            )
            y, valuation = syracuse_step(y)
            word.append(valuation)


def returned_windows(j: int) -> list[Window]:
    """Enumerate L341-convention returned down-windows at one level."""
    return list(iter_returned_windows(j))


def carry(word: tuple[int, ...]) -> int:
    """c_w = sum_i 3^(g-i) 2^A_(i-1), with one-based i."""
    g = len(word)
    prefix = 0
    total = 0
    for zero_based_i, valuation in enumerate(word):
        total += 3 ** (g - zero_based_i - 1) * (1 << prefix)
        prefix += valuation
    return total


def inspect_window(window: Window, counters: dict[str, int]) -> None:
    """Apply every load-bearing exact predicate to one returned window."""
    j, x0, xg, word = window.j, window.x0, window.xg, window.word
    g, E = window.g, window.E
    c_w = carry(word)
    power3 = 3**g
    power2_E = 1 << E

    require(
        power2_E * xg == power3 * x0 + c_w,
        f"transfer fails: {window}, carry={c_w}",
    )
    counters["transfer identities"] += 1

    require(word[0] >= 2, f"down-exit has v1<2: {window}")
    counters["forced first-step depths"] += 1

    prefix = 0
    for i, valuation in enumerate(word, start=1):
        trailing = E - prefix
        require(
            trailing >= g - i + 1,
            f"trailing valuation bound fails: {window}, i={i}",
        )
        counters["trailing valuation inequalities"] += 1
        prefix += valuation

    normalized_carry = Fraction(c_w, power2_E)
    carry_ceiling = Fraction(power3, 1 << g) - 1
    require(
        normalized_carry <= carry_ceiling,
        f"carry ceiling fails: {window}, carry={normalized_carry}, "
        f"ceiling={carry_ceiling}",
    )
    counters["carry-capacity inequalities"] += 1

    k = word[0]
    sharpened_ceiling = (
        Fraction(2, 3) * (1 + Fraction(1, 1 << k)) * Fraction(power3, 1 << g) - 1
    )
    require(
        normalized_carry <= sharpened_ceiling,
        f"first-depth carry ceiling fails: {window}, "
        f"carry={normalized_carry}, ceiling={sharpened_ceiling}",
    )
    counters["first-depth carry inequalities"] += 1

    if k == 2:
        x1, observed_k = syracuse_step(x0)
        require(observed_k == 2, f"recomputed v1 mismatch: {window}")
        tail_word = word[1:]
        tail_E = sum(tail_word)
        tail_carry = carry(tail_word)
        require(
            (1 << tail_E) * xg == 3 ** (g - 1) * x1 + tail_carry,
            f"tail transfer fails: {window}",
        )
        require(
            Fraction(tail_carry, 1 << tail_E)
            <= Fraction(3 ** (g - 1), 1 << (g - 1)) - 1,
            f"tail carry ceiling fails: {window}",
        )
        counters["v1=2 tail-transfer/carry pairs"] += 1

    master_rhs = 1 + (1 << j) * (1 - Fraction(2 * power3, power2_E))
    require(
        Fraction(power3, 1 << g) > master_rhs,
        f"master inequality fails: {window}, rhs={master_rhs}",
    )
    counters["general-D master inequalities"] += 1

    expensive = power2_E >= 4 * power3
    if expensive:
        require(
            Fraction(power3, 1 << g) > Fraction(4, 3) * (1 << (j - 1)) + 3,
            f"D>=2 sharpened floor fails: {window}",
        )
        counters["D>=2 sharpened floor inequalities"] += 1

    under_floor = 10_000 * g <= 17_095 * (j - 1)
    if under_floor:
        require(
            power2_E < 4 * power3,
            f"cheapness contrapositive fails: {window}",
        )
        counters["under-floor cheapness implications"] += 1


def run_census(max_j: int) -> tuple[list[Window], dict[str, int]]:
    counters = {
        "transfer identities": 0,
        "forced first-step depths": 0,
        "trailing valuation inequalities": 0,
        "carry-capacity inequalities": 0,
        "first-depth carry inequalities": 0,
        "v1=2 tail-transfer/carry pairs": 0,
        "general-D master inequalities": 0,
        "D>=2 sharpened floor inequalities": 0,
        "under-floor cheapness implications": 0,
    }
    all_windows: list[Window] = []
    for j in range(1, max_j + 1):
        level_windows = returned_windows(j)
        all_windows.extend(level_windows)
        print(f"  level j={j:2d}: {len(level_windows):5d} returned down-windows")
        for window in level_windows:
            inspect_window(window, counters)
    return all_windows, counters


def check_power_certificates(checker: Checker) -> None:
    """Exact certificates for the strict coefficient bracket."""
    checker.check(
        "lower coefficient certificate: 3^17095 < 2^27095",
        3**17_095 < 2**27_095,
    )
    checker.check(
        "upper coefficient certificate: 3^17096 > 2^27096",
        3**17_096 > 2**27_096,
    )


def check_corridor_comparison(checker: Checker) -> None:
    """The four-decimal floor is more than 2.57 times both quoted entrance slopes."""
    floor = Fraction(17_095, 10_000)
    quoted_entrance_slope = Fraction(100_000, 150_658)
    rider_entrance_slope = Fraction(100_000, 150_563)
    checker.check(
        "floor-to-quoted-entrance slope ratio > 2.57 (exact cross-product)",
        floor > Fraction(257, 100) * quoted_entrance_slope,
    )
    checker.check(
        "floor-to-entrance slope ratio > 2.57 under the errata-rider entropy too",
        floor > Fraction(257, 100) * rider_entrance_slope,
    )
    ratio = floor / quoted_entrance_slope
    rider_ratio = floor / rider_entrance_slope
    print(
        "  corridor comparison: exact floor/quoted-slope ratio "
        f"{ratio.numerator}/{ratio.denominator}; approximate value {float(ratio):.8f}"
    )
    print(
        "  corridor comparison under the errata rider: "
        f"{rider_ratio.numerator}/{rider_ratio.denominator}; "
        f"approximate value {float(rider_ratio):.8f}"
    )


def check_identity_clauses(checker: Checker, windows: list[Window]) -> None:
    """Clauses (d), (e), (f): the excess identity and its two floors."""
    counters = {
        "excess identities": 0,
        "pointwise pins": 0,
        "run-mass criteria": 0,
        "geometric floors": 0,
    }
    heaviest = Fraction(0)
    heaviest_window: Window | None = None
    try:
        for window in windows:
            run_mass = inspect_identity(window, syracuse_step, counters)
            if run_mass > heaviest:
                heaviest, heaviest_window = run_mass, window
        checker.check("clauses (d), (e), (f) on every returned window", True)
    except IdentityError as exc:
        checker.check("clauses (d), (e), (f) on every returned window", False, str(exc))
        return

    ln2_low = ln2_lower_bound()
    checker.check(
        "3 ln 2 > 207/100 by a four-term artanh(1/3) partial sum",
        3 * ln2_low > Fraction(207, 100),
        f"partial sum gives {float(3 * ln2_low)}",
    )
    if heaviest_window is not None:
        checker.check(
            "the censused maximum run mass stays under 207/100, so the census "
            "hosts no D >= 2 window (clause (e))",
            heaviest < Fraction(207, 100),
            f"observed {float(heaviest)}",
        )
        print(
            "  heaviest run mass in the census: "
            f"{heaviest.numerator}/{heaviest.denominator} "
            f"(approximate value {float(heaviest):.6f}) at "
            f"j={heaviest_window.j}, x0={heaviest_window.x0}, "
            f"g={heaviest_window.g}"
        )

    levels = (10, 20, 30, 40, 60, 100)
    sharpened = [(j, clause_a_gap_floor(j), identity_gap_floor(j)) for j in levels]
    checker.check(
        "clause (f)'s gap floor strictly exceeds clause (a)'s at every tabulated level",
        all(floor_f > floor_a for _, floor_a, floor_f in sharpened),
        str(sharpened),
    )
    print("  gap floors, clause (a) against clause (f):")
    for j, floor_a, floor_f in sharpened:
        print(f"    j={j:3d}: (a) g >= {floor_a:3d}, (f) g >= {floor_f:3d}")
    print("  clause (f) with a dip floor x_i >= 2^m, at j=40:")
    dips = [(m, identity_gap_floor(40, m)) for m in range(7)]
    checker.check(
        "the dip-conditional floor is monotone in m and more than doubles by m = 6",
        all(dips[m][1] <= dips[m + 1][1] for m in range(6))
        and dips[6][1] > 2 * dips[0][1],
        str(dips),
    )
    checker.check(
        "every dip-conditional floor clears the (f) implication g > (207/100) 2^m",
        all(value > Fraction(207, 100) * (1 << m) for m, value in dips),
        str(dips),
    )
    print("    " + ", ".join(f"m={m}: g >= {value}" for m, value in dips))
    print("  substantive identity check counts:")
    for name, count in counters.items():
        print(f"    {name}: {count}")


def run_deep_scan(checker: Checker, base_windows: list[Window]) -> None:
    """--full: extend the census through j=23 for the fences' emptiness datum."""
    total = len(base_windows)
    max_excess = max(Fraction(1 << w.E, 3**w.g) for w in base_windows)
    expensive = 0
    for j in range(18, 24):
        count = 0
        for window in iter_returned_windows(j):
            count += 1
            if (1 << window.E) >= 4 * 3**window.g:
                expensive += 1
            excess = Fraction(1 << window.E, 3**window.g)
            if excess > max_excess:
                max_excess = excess
        total += count
        print(f"  deep level j={j:2d}: {count:6d} returned down-windows")
    checker.check(
        "deep census totals 1,134,923 returned windows through j=23",
        total == 1_134_923,
        f"observed {total}",
    )
    checker.check(
        "deep census: the D>=2 antecedent stays empty through j=23",
        expensive == 0,
        f"observed {expensive}",
    )
    checker.check(
        "deep census: the largest excess through j=23 is 2^D = 2^20/3^12 < 2",
        max_excess == Fraction(1 << 20, 3**12) and max_excess < 2,
        f"observed {max_excess}",
    )


def main() -> None:
    parser = evidence_parser(
        "Verify L546 on an exhaustive finite census of returned Syracuse "
        "down-windows, with exact carry and coefficient certificates."
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="extend the census scan through j=23 (the fences' emptiness datum)",
    )
    args = parser.parse_args()
    max_j = 14 if args.quick and not args.full else 17
    checker = Checker()
    started = time.monotonic()

    try:
        windows, counters = run_census(max_j)
        checker.check(
            f"all exact per-window predicates through j={max_j}",
            True,
        )
    except EvidenceError as exc:
        windows, counters = [], {}
        checker.check(
            f"all exact per-window predicates through j={max_j}",
            False,
            str(exc),
        )

    if windows:
        expensive = [w for w in windows if (1 << w.E) >= 4 * 3**w.g]
        under_floor = [w for w in windows if 10_000 * w.g <= 17_095 * (w.j - 1)]
        if max_j == 17:
            checker.check(
                "L341 convention count through j=17 is 17,791 returned windows",
                len(windows) == 17_791,
                f"observed {len(windows)}",
            )
            checker.check(
                "live-definition D>=2 count through j=17 is zero",
                len(expensive) == 0,
                f"observed {len(expensive)}",
            )
            above_floor = [w for w in windows if 10_000 * w.g > 17_095 * (w.j - 1)]
            checker.check(
                "exactly 375 windows lie above the consequent gap floor "
                "(the necessary-condition survivor set)",
                len(above_floor) == 375,
                f"observed {len(above_floor)}",
            )
        else:
            above_floor = [w for w in windows if 10_000 * w.g > 17_095 * (w.j - 1)]

        checker.check(
            "above-floor survivors are not mislabeled as expensive "
            "(a cheap survivor exists)",
            any((1 << w.E) < 4 * 3**w.g for w in above_floor),
        )
        sharpness_pool = [w for w in above_floor if w.j > 1]
        require(bool(sharpness_pool), "no above-floor survivor has j>1")
        sharpest = min(
            sharpness_pool,
            key=lambda w: Fraction(w.g, w.j - 1),
        )
        ratio = Fraction(sharpest.g, sharpest.j - 1)
        print(
            f"  census totals: windows={len(windows)}, D>=2={len(expensive)}, "
            f"under-floor antecedent={len(under_floor)}"
        )
        max_excess = max(Fraction(1 << w.E, 3**w.g) for w in windows)
        checker.check(
            "the largest excess in the census is 2^D = 2^20/3^12 < 2",
            max_excess == Fraction(1 << 20, 3**12) and max_excess < 2,
            f"observed {max_excess}",
        )
        print(
            "  necessary-condition survivor datum (NOT D>=2 sharpness): "
            "min g/(j-1) over above-floor windows is "
            f"{ratio.numerator}/{ratio.denominator} "
            f"(approximate value {float(ratio):.8f}) at "
            f"j={sharpest.j}, x0={sharpest.x0}, g={sharpest.g}, E={sharpest.E}"
        )
        print("  substantive exact predicate counts:")
        for name, count in counters.items():
            print(f"    {name}: {count}")

    check_identity_clauses(checker, windows)
    check_power_certificates(checker)
    check_corridor_comparison(checker)
    if args.full:
        run_deep_scan(checker, windows)
    elapsed = time.monotonic() - started
    print(f"L546 finite evidence completed in {elapsed:.3f}s")
    sys.exit(checker.finish())


if __name__ == "__main__":
    main()
