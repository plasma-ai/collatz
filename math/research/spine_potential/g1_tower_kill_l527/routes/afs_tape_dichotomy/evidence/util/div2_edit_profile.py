#!/usr/bin/env python3
"""Exact edit profiles for division by two on EVG25 base-3/2 tapes."""

from fractions import Fraction
from pathlib import Path
import csv


def afs(n: int) -> str:
    """EVG25 Prop. 2.2: a0=2n mod 3; n1=(2n-a0)/3."""
    if n == 0:
        return ""
    least_first = []
    while n:
        a = (2 * n) % 3
        least_first.append(str(a))
        n = (2 * n - a) // 3
    return "".join(reversed(least_first))


def profile(left: str, right: str) -> tuple[int, int, int, int]:
    p = 0
    while p < min(len(left), len(right)) and left[p] == right[p]:
        p += 1
    s = 0
    while (s < min(len(left), len(right)) - p
           and left[-1 - s] == right[-1 - s]):
        s += 1
    return p, s, len(left) - p - s, len(right) - p - s


def median(values):
    ordered = sorted(values)
    m = len(ordered)
    if m % 2:
        return ordered[m // 2]
    return (ordered[m // 2 - 1] + ordered[m // 2]) / 2


def dec(q: Fraction, places: int = 4) -> str:
    whole, rem = divmod(q.numerator, q.denominator)
    digits = []
    for _ in range(places):
        rem *= 10
        digit, rem = divmod(rem, q.denominator)
        digits.append(str(digit))
    return f"{whole}." + "".join(digits)


# Trust gate: the printed odd-step append law.
for n in range(1, 40, 2):
    assert afs((3 * n + 1) // 2) == afs(n) + "1"

rows = []
bit_sizes = [8, 16, 24, 32, 48, 64, 96, 128]
for bits in bit_sizes:
    lo = 1 << (bits - 1)
    span = (1 << (bits - 1)) - 1
    for i in range(25):
        # Sample an odd m, then profile the even step 2m -> m.
        m = lo + span * (2 * i + 1) // 50
        m |= 1
        n = 2 * m
        left, right = afs(n), afs(m)
        p, s, wl, wr = profile(left, right)
        length = max(len(left), len(right))
        rows.append(("size", bits, n, len(left), len(right), p, s, wl, wr,
                     Fraction(p, length), Fraction(max(wl, wr), length)))


def collatz(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


orbit_rows = []
for seed in (27, 703, 26623):
    x = seed
    for step in range(250):
        if x % 2 == 0:
            left, right = afs(x), afs(x // 2)
            p, s, wl, wr = profile(left, right)
            length = max(len(left), len(right))
            row = ("orbit", seed, x, len(left), len(right), p, s, wl, wr,
                   Fraction(p, length), Fraction(max(wl, wr), length))
            rows.append(row)
            orbit_rows.append((step,) + row)
        x = collatz(x)

out_dir = Path(__file__).parent
with (out_dir / "profiles.csv").open("w", newline="") as fh:
    writer = csv.writer(fh)
    writer.writerow([
        "source", "group", "even_n", "len_n", "len_half",
        "common_prefix", "common_suffix", "edit_width_n",
        "edit_width_half", "prefix_ratio", "edit_width_ratio",
    ])
    writer.writerows(rows)

lines = [
    "AFS division-by-two edit probe",
    "source convention: EVG25 arXiv:2504.13716, Proposition 2.2; "
    "<0>=epsilon, a0=2n mod 3, n1=(2n-a0)/3, word written MSD..LSD",
    "PASS trust gate: EVG25 Corollary 3.2 odd-step append-1 law on "
    "n=1,3,...,39 (20/20)",
    "sample: 200 odd m across eight binary size bands, profiling <2m> vs <m>",
    "orbit replay: first 250 T-positions for seeds 27, 703, 26623; "
    "every even position profiled",
    "",
    "bits | count | tape length range | median prefix ratio | "
    "median suffix | median edit-width ratio | max prefix ratio",
    "---|---:|---|---:|---:|---:|---:",
]
for bits in bit_sizes:
    group = [r for r in rows if r[0] == "size" and r[1] == bits]
    lengths = [max(r[3], r[4]) for r in group]
    prs = [r[9] for r in group]
    suffixes = [Fraction(r[6]) for r in group]
    widths = [r[10] for r in group]
    lines.append(
        f"{bits} | {len(group)} | {min(lengths)}-{max(lengths)} | "
        f"{dec(median(prs))} | {dec(median(suffixes), 1)} | "
        f"{dec(median(widths))} | {dec(max(prs))}"
    )

orbit_only = [r for r in rows if r[0] == "orbit"]
oprs = [r[9] for r in orbit_only]
owidths = [r[10] for r in orbit_only]
large_groups = [r for r in rows if r[0] == "size" and r[1] >= 64]
large_prefix = median([r[9] for r in large_groups])
large_width = median([r[10] for r in large_groups])
assert large_prefix < Fraction(1, 10)
assert large_width > Fraction(9, 10)
lines.extend([
    "",
    f"orbit even-step count: {len(orbit_only)}",
    f"orbit median prefix ratio: {dec(median(oprs))}",
    f"orbit median edit-width ratio: {dec(median(owidths))}",
    f"large-size (64-128 bit) median prefix ratio: {dec(large_prefix)}",
    f"large-size (64-128 bit) median edit-width ratio: {dec(large_width)}",
    "verdict language: global evidence — edits begin near the most-significant "
    "end and occupy a proportional (typically nearly full) tape region",
    "CHECKS=22 FAILURES=0",
])

output = "\n".join(lines) + "\n"
(out_dir / "output.txt").write_text(output)
print(output, end="")
