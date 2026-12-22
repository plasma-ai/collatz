"""Check the first minimum at the middle date and both periodic counts.

Run from the claim directory with
uv run --no-sync python evidence/main.py

Use exact integers, the Python standard library and the repository tools.
Expect a few seconds for the full check. For N starting at one, check
the tilted cuts through 10, the coefficient identity through 96, a full
period of high starts through 8 and a full period of middle sites through 6.
With --quick the four limits are 6, 24, 5 and 4. Both modes use tilt 1/128
and the auxiliary tilts 1/2, 1/3 and 1/4. The checks cover finite identities
only. They give no bound on the limiting mass above one.
"""

from __future__ import annotations

from math import comb

from tools import Checker, evidence_parser

TILTS = (2, 3, 4, 128)
Entry = tuple[int, int]


def path(x: int, steps: int) -> list[int]:
    """List shortcut states, including the start and the endpoint."""
    values = [x]
    for _ in range(steps):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        values.append(x)
    return values


def direct_sources(n: int, cap: int) -> list[Entry]:
    """Enumerate all starts that can reach a middle site through the cap."""
    sources = []
    for x in range(1, (cap << n) + 1):
        values = path(x, 2 * n)
        if values[n] <= cap and values.index(min(values)) == n:
            sources.append((x, values[n]))
    return sources


def cut_sources(n: int, q: int, cap: int) -> list[Entry]:
    """Combine the retained suffixes and strict inverse prefixes at tilt 1/q."""
    sources = []
    # A head satisfies z <= cap * 2**(n/q) < cap * (cap + 1).
    for z in range(1, cap * (cap + 1)):
        # Beyond q times the bit length, positivity alone enforces the tilt.
        values = path(z, max(2 * n, q * z.bit_length()))
        power = z**q
        if any(x**q << i < power for i, x in enumerate(values)):
            continue
        y = min(values[: n + 1])
        j = values.index(y)
        if y > cap or min(values[: n + j + 1]) < y:
            continue
        row = [z]
        for h in range(1, n - j + 1):
            earlier = []
            for x in row:
                earlier.append(2 * x)
                if x % 3 == 2:
                    earlier.append((2 * x - 1) // 3)
            row = [x for x in earlier if x**q > power << h]
        sources.extend((x, y) for x in row)
    return sorted(sources)


def half_counts(limit: int) -> list[tuple[int, int]]:
    """Count words with strictly negative or positive gain on every prefix."""
    down = [1]
    up = [1]
    counts = [(1, 1)]
    for n in range(1, limit + 1):
        left, right = [0, *down], [*down, 0]
        down = [left[i] + right[i] if 3**i < 2**n else 0 for i in range(n + 1)]
        left, right = [0, *up], [*up, 0]
        up = [left[i] + right[i] if 3**i > 2**n else 0 for i in range(n + 1)]
        counts.append((sum(down), sum(up)))
    return counts


def residue_rows(n: int) -> list[int]:
    """Compute 2**n times the proposed coefficient at each middle residue."""
    modulus = 3**n
    past = [0] * modulus
    future = []
    for x in range(2**n):
        values = path(x, n)
        count = 0
        positive = True
        for j, v in enumerate(values[:-1], 1):
            count += v % 2
            positive &= 3**count > 2**j
        future.append(positive)
        count = 0
        for j, v in enumerate(reversed(values[:-1]), 1):
            count += v % 2
            if 3**count >= 2**j:
                break
        else:
            # All inputs x + 2**n * t land at values[-1] + 3**count * t.
            step = 3**count
            for r in range(values[-1] % step, modulus, step):
                past[r] += step
    return [past[y % modulus] * future[y % 2**n] for y in range(6**n)]


def direct_row(y: int, n: int) -> int:
    """Sum 3**k over actual inverse paths after checking the forward minimum."""
    if min(path(y, n)) < y:
        return 0
    result = 0
    stack = [(y, n, 1)]
    while stack:
        site, remaining, weight = stack.pop()
        if remaining == 0:
            result += weight
            continue
        stack.append((2 * site, remaining - 1, weight))
        odd, rem = divmod(2 * site - 1, 3)
        if rem == 0 and odd > y:
            stack.append((odd, remaining - 1, 3 * weight))
    return result


def multiplier_row(y: int, n: int) -> int:
    """Sum 3**k over inverse paths minimizing the multiplier at the center."""
    power = 1
    for j, site in enumerate(path(y, n)[:-1], 1):
        if site % 2:
            power *= 3
        if power <= 2**j:
            return 0
    result = 0
    stack = [(y, n, 1)]
    while stack:
        site, remaining, weight = stack.pop()
        if remaining == 0:
            result += weight
            continue
        stack.append((2 * site, remaining - 1, weight))
        odd, rem = divmod(2 * site - 1, 3)
        if rem == 0 and 3 * weight < 2 ** (n - remaining + 1):
            stack.append((odd, remaining - 1, 3 * weight))
    return result


def main() -> int:
    """Compare the finite cuts, coefficients and full periods."""
    args = evidence_parser(__doc__).parse_args()
    cuts, terms, starts, sites = (6, 24, 5, 4) if args.quick else (10, 96, 8, 6)
    if args.quick:
        print(
            f'Quick mode checks cuts through {cuts}, coefficients through {terms}, '
            f'high starts through {starts} and middle sites through {sites}.'
        )
    chk = Checker()
    for n in range(1, cuts + 1):
        for q in TILTS:
            cap = 1
            while (cap + 1) ** q <= 2**n:
                cap += 1
            direct = direct_sources(n, cap)
            chk.check(
                f'First minimum by source and site for N={n}, tilt 1/{q}, cap {cap}',
                direct == cut_sources(n, q, cap),
            )

    counts = half_counts(terms)
    tails = [0]
    for n in range(1, terms + 1):
        tails.append(sum(comb(n, i) for i in range(n + 1) if 3**i > 2**n))
        coefficient = sum(tails[j] * counts[n - j][1] for j in range(1, n + 1))
        chk.check(
            f'Positive prefix coefficient at N={n}',
            n * counts[n][1] == coefficient,
        )

    for n in range(1, starts + 1):
        negative, positive = counts[n]
        base, period = 2 ** (6 * n), 2 ** (2 * n)
        hits = 0
        for x in range(base, base + period):
            values = path(x, 2 * n)
            hits += values.index(min(values)) == n
        chk.check(
            f'Middle minima among {period} high starts at N={n}',
            hits == negative * positive,
        )

    for n in range(1, sites + 1):
        negative, positive = counts[n]
        rows = residue_rows(n)
        base, period = 2 ** (6 * n), 6**n
        chk.check(
            f'Mean periodic coefficient at N={n}',
            sum(rows) == 3**n * negative * positive,
        )
        mismatches = [
            y
            for y in range(base, base + period)
            if direct_row(y, n) != rows[y % period]
        ]
        chk.check(
            f'Inverse paths at {period} high middle sites at N={n}',
            not mismatches,
            f'First differing sites {mismatches[:5]}',
        )
        chk.check(
            f'Multiplier minima at the first {period} middle sites at N={n}',
            all(multiplier_row(y, n) == rows[y % period] for y in range(1, period + 1)),
        )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
