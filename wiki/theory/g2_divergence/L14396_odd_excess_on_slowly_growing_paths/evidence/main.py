"""Check the two finite exclusions for odd excess and their spread boundary.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/evidence/main.py
Allow several seconds with the repository tools and exact integers.
No data files are needed. Full mode tries every c = 5 mod 8 below 400000
and every positive odd source below 200001. Quick mode uses c below 400
and sources below 201. Both check the equal-depth counterexample.
The reduction, existence of lifts and asymptotic estimates are on paper.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser, syr_step


def advance(d: int, w: int, gap: int) -> tuple[int, int] | None:
    """Return the next pair, (0, 0) for a meeting or None for rejection."""
    p = 3 * w + 1 - (1 << d)
    if p < 0:
        return None
    if p == 0:
        return (0, 0)
    order = (p & -p).bit_length() - 1
    if order == d + gap:
        return None
    rival = min(order, d + gap)
    return d + gap - rival, p >> rival


def check_spread(checker: Checker, quick: bool) -> None:
    """Exhaust the strict spread tree after each possible last deficit."""
    visited = longest = 0
    for c in range(5, 400 if quick else 400000, 8):
        # Store the extrema and current numerator with denominator 2^A.
        stack = [(1, 3, 4, 3, 0, (3 * c + 1) // 4)]
        while stack:
            i, low, high, current, d, w = stack.pop()
            visited += 1
            longest = max(longest, i)
            if i >= 434 or w % 2 != int(d > 0):
                checker.check(f'Depth or parity at c={c}, gap {i}', False)
                return
            for gap in (1, 2):
                pair = advance(d, w, gap)
                if pair == (0, 0):
                    checker.check(f'Meeting at c={c}, gap {i + 1}', False)
                    return
                if pair is None:
                    continue
                new = 3 * current
                lo = min(low << gap, new)
                hi = max(high << gap, new)
                if hi * 2**18 < lo * 3**12:
                    stack.append((i + 1, lo, hi, new, *pair))
    checker.check(
        f'No meeting from the last deficit in {visited} nodes, max depth {longest}',
        (visited, longest) == ((1880, 139) if quick else (977349, 433)),
    )


def check_sources(checker: Checker, quick: bool) -> None:
    """Generate all qualifying offsets and reject them on the floor prefix."""
    pairs = set()
    for source in range(1, 201 if quick else 200001, 2):
        x = source
        power = 1
        duration = 0
        for _ in range(200):
            if x == 1:
                break
            x, gap = syr_step(x)
            power *= 3
            duration += gap
            d = 0
            while power > 1 << (duration + d):
                w = x - (1 << d)
                if 0 <= w <= 200000 << d:
                    pairs.add((d, w))
                d += 1
        if x != 1:
            checker.check(f'Entry at one for {source} within 200 returns', False)
            return

    totals = [(3**i).bit_length() - 1 for i in range(201)]
    prefix = [b - a for a, b in zip(totals, totals[1:])]
    longest = 0
    for initial in sorted(pairs):
        d, w = initial
        for i, gap in enumerate(prefix, 1):
            pair = advance(d, w, gap)
            if pair is None:
                longest = max(longest, i)
                break
            if pair == (0, 0):
                checker.check(f'Meeting from {initial} at gap {i}', False)
                return
            d, w = pair
        else:
            checker.check(f'Rejection of {initial} within 200 gaps', False)
            return
    checker.check(
        f'All {len(pairs)} offsets rejected, last rejection on gap {longest}',
        (len(pairs), longest) == ((242, 56) if quick else (106239, 169)),
    )


def check_boundary(checker: Checker) -> None:
    """Follow both actual paths and compare exact multiplier extrema."""
    x, y = 124445904889, 62222952447
    multipliers = [Fraction(1)]
    for _ in range(23):
        x, gap = syr_step(x)
        y, _ = syr_step(y)
        multipliers.append(multipliers[-1] * Fraction(3, 2**gap))
    checker.check(
        'Equal-depth meeting at the exact boundary',
        x == y == 170486354603
        and max(multipliers) / min(multipliers) == Fraction(3**12, 2**18),
    )


def main() -> int:
    """Check all finite steps or just the restricted quick ranges."""
    args = evidence_parser('Check the spread and projected sources.').parse_args()
    checker = Checker()
    check_boundary(checker)
    check_spread(checker, args.quick)
    check_sources(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
