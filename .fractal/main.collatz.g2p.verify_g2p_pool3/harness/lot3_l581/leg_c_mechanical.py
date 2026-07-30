#!/usr/bin/env python3
"""Exact mechanical-word and record-inventory audit for L581's corollary.

The author guesses e(n) with a floating approximation and corrects against a
precomputed power table, then silently shifts to the first ``11``.  This leg
uses an incremental two-versus-three power race, analyzes both the card's
unshifted word and the author's shifted schedule, and keeps all values exact.
"""

from __future__ import annotations

import argparse
import subprocess
from fractions import Fraction
from pathlib import Path

PIN = "bfee10d38d829b5326df0e757213070aea9bde8d"
TARGETS = {
    "math/g2_divergence/div/L581_supercritical_count_escape/_index.md":
        "298c0515f66a5bfc34f00e0ce3a46c9d3a9af685",
    "math/g2_divergence/div/L581_supercritical_count_escape/_proof.md":
        "2ebb1777ceebb72ce424238405c348fbad453d33",
    "math/g2_divergence/div/L581_supercritical_count_escape/evidence/main.py":
        "1609b5e28ee412dd5791703c5b6728bc627bada1",
    "math/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index.md":
        "2bfa9911735c9590103019a367bfb8341481c186",
}

RUNGS = [
    # h, q, successor h', q'
    (3, 2, 8, 5),
    (19, 12, 65, 41),
    (84, 53, 485, 306),
    (1054, 665, 24727, 15601),
]


def bind(root: Path) -> None:
    for path, expected in TARGETS.items():
        got = subprocess.run(
            ["git", "rev-parse", f"{PIN}:{path}"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
        if got != expected:
            raise AssertionError(
                f"frozen input mismatch for {path}: got {got}, want {expected}"
            )
        print(f"PASS frozen input: {path} -> {got}")


def power_race(limit: int) -> list[int]:
    """Return e(n)=max{j:3^j<=2^n}, advancing powers rather than searching."""
    e_values: list[int] = []
    exponent = 0
    power3 = 1
    power2 = 1
    for n in range(limit + 1):
        while 3 * power3 <= power2:
            power3 *= 3
            exponent += 1
        if not power3 <= power2 < 3 * power3:
            raise AssertionError(
                f"power-race bracket failed at n={n}, e={exponent}"
            )
        e_values.append(exponent)
        power2 <<= 1
    return e_values


def binary_e(n: int) -> int:
    """Independent direct-search check of the power-race result."""
    lo, hi = 0, n + 1
    target = 1 << n
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if 3**mid <= target:
            lo = mid
        else:
            hi = mid
    return lo


def schedule(
    e_values: list[int], shift: int, horizon: int
) -> tuple[list[int], list[Fraction]]:
    word = [
        e_values[shift + n + 1] - e_values[shift + n]
        for n in range(horizon)
    ]
    if any(bit not in (0, 1) for bit in word):
        raise AssertionError(f"non-binary mechanical increment at shift={shift}")
    base_e = e_values[shift]
    aa = [
        Fraction(3 ** (e_values[shift + n] - base_e), 1 << n)
        for n in range(horizon + 1)
    ]
    return word, aa


def analyze(
    word: list[int], aa: list[Fraction], shift: int
) -> tuple[list[tuple[int, Fraction, int, Fraction]], int]:
    horizon = len(word)
    if not all(Fraction(1, 3) < a < 3 for a in aa):
        raise AssertionError(f"multiplier band failed at shift={shift}")

    minimum_odd: Fraction | None = None
    for n in range(1, horizon + 1):
        if word[n - 1]:
            candidate = aa[n - 1]
            minimum_odd = (
                candidate if minimum_odd is None
                else min(minimum_odd, candidate)
            )
        if minimum_odd is not None and not aa[n] / minimum_odd < 9:
            raise AssertionError(
                f"ratio<9 failed at shift={shift}, n={n}, "
                f"ratio={aa[n]/minimum_odd}"
            )

    # Match the author's undocumented convention: records among N>=1,
    # initialized below every positive multiplier.
    best = Fraction(0)
    records: list[tuple[int, Fraction, int, Fraction]] = []
    # H(N), the mass of all odd indices before N, obeys this exact one-step
    # carry recurrence.  At a record every one of those indices is
    # supercritical, so H(N)=S(N), without a quadratic large-Fraction sum.
    all_odd_mass = Fraction(0)
    odd_count = 0
    for n in range(1, horizon + 1):
        if word[n - 1]:
            all_odd_mass = Fraction(3, 2) * all_odd_mass + Fraction(1, 2)
            odd_count += 1
        else:
            all_odd_mass /= 2
        if aa[n] > best:
            best = aa[n]
            if any(
                word[j] and not aa[j] < aa[n]
                for j in range(n)
            ):
                raise AssertionError(
                    "positive-time record left a non-supercritical odd index: "
                    f"shift={shift}, n={n}"
                )
            if all_odd_mass < Fraction(odd_count, 3):
                raise AssertionError(
                    f"record mass bound failed: shift={shift}, n={n}, "
                    f"S={all_odd_mass}, nu={odd_count}"
                )
            records.append((n, aa[n], odd_count, all_odd_mass))

    # Standard all-time records include A(0).  Count strict later records.
    global_best = aa[0]
    strict_after_zero = 0
    for n in range(1, horizon + 1):
        if aa[n] > global_best:
            global_best = aa[n]
            strict_after_zero += 1
    return records, strict_after_zero


def b_safe(h: int, q: int, hp: int, qp: int) -> tuple[int, int]:
    m = qp * ((1 << (hp - 2)) - 2 * q)
    if m <= 1:
        raise AssertionError(f"M<=1 at rung {(h,q)}")
    return (m - 1).bit_length() - 1, m


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--horizon", required=True, type=int)
    parser.add_argument("--identity-samples", required=True, type=int)
    args = parser.parse_args()
    if not 4096 <= args.horizon <= 50000:
        raise SystemExit("--horizon must lie in [4096,50000]")
    if not 1 <= args.identity_samples <= args.horizon:
        raise SystemExit("--identity-samples must lie in [1,horizon]")

    root = args.root.resolve()
    bind(root)
    # Four extra positions suffice to locate the author's first 11 before
    # sizing the final race.
    preliminary = power_race(16)
    prelim_word = [
        preliminary[n + 1] - preliminary[n] for n in range(len(preliminary) - 1)
    ]
    first_11 = next(
        i for i in range(len(prelim_word) - 1)
        if prelim_word[i] == prelim_word[i + 1] == 1
    )
    e_values = power_race(args.horizon + first_11 + 1)

    # Different primitive cross-check: direct binary searches at a fixed,
    # command-line-bounded sample spread.
    sample_indices = {
        (k * (args.horizon + first_11)) // args.identity_samples
        for k in range(args.identity_samples + 1)
    }
    for n in sorted(sample_indices):
        if binary_e(n) != e_values[n]:
            raise AssertionError(
                f"e(n) identity mismatch at n={n}: "
                f"race={e_values[n]}, search={binary_e(n)}"
            )
    print(
        "PASS e(n)=max{j:3^j<=2^n}: "
        f"{len(sample_indices)} exact power-search cross-checks"
    )

    unshifted_word, unshifted_a = schedule(e_values, 0, args.horizon)
    shifted_word, shifted_a = schedule(e_values, first_11, args.horizon)
    unshifted_records, unshifted_global = analyze(
        unshifted_word, unshifted_a, 0
    )
    shifted_records, shifted_global = analyze(
        shifted_word, shifted_a, first_11
    )

    if unshifted_global != 0:
        raise AssertionError(
            "unshifted A(N) unexpectedly has an all-time record after A(0)"
        )
    if len(unshifted_records) < 8 or len(shifted_records) < 8:
        raise AssertionError(
            "too few bounded positive-time record witnesses: "
            f"unshifted={len(unshifted_records)}, shifted={len(shifted_records)}"
        )
    if unshifted_records[-1][2] <= unshifted_records[3][2]:
        raise AssertionError("unshifted record counts did not grow on the horizon")
    if shifted_records[-1][2] <= shifted_records[3][2]:
        raise AssertionError("shifted record counts did not grow on the horizon")

    print(
        "PASS unshifted positive-time inventory: "
        f"{len(unshifted_records)} records through N={args.horizon}; "
        f"last (N,nu,floor(S))=({unshifted_records[-1][0]},"
        f"{unshifted_records[-1][2]},"
        f"{unshifted_records[-1][3].numerator // unshifted_records[-1][3].denominator})"
    )
    print(
        "PASS author-shift inventory: "
        f"first 11 at shift={first_11}; {len(shifted_records)} records; "
        f"last (N,nu,floor(S))=({shifted_records[-1][0]},"
        f"{shifted_records[-1][2]},"
        f"{shifted_records[-1][3].numerator // shifted_records[-1][3].denominator})"
    )
    print(
        "REFUTATION WITNESS (record inventory as stated): for the card's "
        "unshifted word, A(0)=1 and exact irrationality gives A(N)<1 for "
        f"every 1<=N<={args.horizon}; standard all-time records therefore "
        "have no positive member.  The author silently changes to shift=3 "
        "and initializes best=0.  The positive-time reinterpretation survives "
        "but is not the filed record-high inventory."
    )

    ceilings: list[tuple[int, int, int, int]] = []
    for h, q, hp, qp in RUNGS:
        b, m = b_safe(h, q, hp, qp)
        if b < hp - 2:
            raise AssertionError(
                f"B_safe>=h'-2 failed at {(h,q)}: {b} < {hp-2}"
            )
        ceilings.append((h, q, hp, b))
    print(
        "PASS L584 Theorem-C arithmetic interface (documentary only): "
        + ", ".join(
            f"({h},{q}) h'={hp} B_safe={b}" for h, q, hp, b in ceilings
        )
    )
    print(
        "ALL MECHANICAL CHECKS PASS: exact power race, both schedule phases, "
        "multiplier band, ratio<9, positive-time records, and four "
        "B_safe>=h'-2 instances.  No finite horizon is labeled an "
        "unboundedness proof."
    )


if __name__ == "__main__":
    main()
