"""Check the complete off-F Green branch witness at 425645.

Run from the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L935_off_f_green_branch_obstruction/evidence/main.py

Default: classify every positive odd start through 150000000, compare the
entire off-branch source list, replay all retained paths, and check the
rational mass and infinite-tail bounds. About 80 MB, under two minutes.
Quick: classify only starts through 1000000 and check all retained paths
and inequalities; this does not certify the full census. No output files.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

ROOT = 425645
PREDECESSOR = 283763
CUTOFF = 150000000
PATH_CAP = 10000
UNKNOWN = 255
MISSES, DOMINANT, SIDE, EMPTY = range(4)


def step(n: int) -> tuple[int, int]:
    """Return the actual odd Collatz successor and its exact exponent."""
    value = 3 * n + 1
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def first_hit(start: int, root: int) -> tuple[int, int, int, int | None]:
    """Stop at one or root; exhausting the cap is an error, not a class."""
    n, length, exponent_sum, last = start, 0, 0, None
    while n not in (1, root):
        last = n
        n, exponent = step(n)
        length += 1
        exponent_sum += exponent
        if length >= PATH_CAP:
            raise ValueError(f"First-hit cap exhausted at source {start}")
    return n, length, exponent_sum, last


def census(root: int, limit: int) -> tuple[list[int], int]:
    """Classify all odd sources by actual paths, with a finite memo table."""
    if limit < root or root <= 1 or root % 2 != 1:
        raise ValueError("The root must be odd, above one, and within the census")
    tags = bytearray([UNKNOWN]) * (limit // 2 + 1)
    tags[0], tags[root // 2] = MISSES, EMPTY
    side_sources: list[int] = []
    dominant_count = 0
    for start in range(1, limit + 1, 2):
        if tags[start // 2] == UNKNOWN:
            n, path = start, []
            while n > limit or tags[n // 2] == UNKNOWN:
                successor, exponent = step(n)
                path.append((n, exponent))
                if len(path) >= PATH_CAP:
                    raise ValueError(f"Census path cap exhausted at source {start}")
                n = successor
            status = tags[n // 2]
            for source, exponent in reversed(path):
                if status == EMPTY:
                    status = DOMINANT if exponent == 1 else SIDE
                if source <= limit:
                    tags[source // 2] = status
        if tags[start // 2] == SIDE:
            side_sources.append(start)
        elif tags[start // 2] == DOMINANT:
            dominant_count += 1
    return side_sources, dominant_count


def main() -> int:
    """Recompute the finite certificate and its exact analytic enclosures."""
    args = evidence_parser(__doc__).parse_args()
    checks = Checker()
    asset = Path(__file__).parent / "assets" / "transient.json"
    data = json.loads(asset.read_text())
    checks.check(
        "asset names the stated root, predecessor and cutoff",
        (data["root"], data["dominant_predecessor"], data["cutoff"])
        == (ROOT, PREDECESSOR, CUTOFF),
    )
    checks.check("literal exponent-one predecessor", step(PREDECESSOR) == (ROOT, 1))
    checks.check("root reaches one and is outside F", first_hit(ROOT, -1)[0] == 1 and ROOT > 200000)

    lower = Fraction(0)
    dominant_valid = True
    dominant_starts: set[int] = set()
    for entry in data["dominant_sources"]:
        start, length, exponent_sum = entry["start"], entry["steps"], entry["exponent_sum"]
        k = entry["sqrt_floor_scaled"]
        h = Fraction(3**length, 2**exponent_sum)
        dominant_valid = dominant_valid and (
            start not in dominant_starts
            and start > 0 and start % 2 == 1
            and first_hit(start, ROOT) == (ROOT, length, exponent_sum, PREDECESSOR)
            and h > 1
            and k * k <= 1024**2 * h < (k + 1) ** 2
        )
        dominant_starts.add(start)
        lower += h**2 * Fraction(k, 1024)
    checks.check("33 distinct literal dominant paths and certified square roots", dominant_valid and len(dominant_starts) == 33)
    checks.check("dominant branch lower bound exceeds 5800000", lower > 5800000)

    side_upper = Fraction(0)
    side_valid = True
    side_starts: list[int] = []
    for entry in data["side_paths"]:
        start, length, exponent_sum, last = (
            entry["start"], entry["steps"], entry["exponent_sum"], entry["last"]
        )
        h = Fraction(3**length, 2**exponent_sum)
        side_valid = side_valid and (
            ROOT < start <= CUTOFF and start % 2 == 1
            and first_hit(start, ROOT) == (ROOT, length, exponent_sum, last)
            and last != PREDECESSOR and 0 < h < 1
        )
        side_starts.append(start)
        side_upper += h**2
    checks.check(
        "86 distinct literal side paths, least source 1135053",
        side_valid and len(side_starts) == 86
        and side_starts == sorted(set(side_starts)) and side_starts[0] == 1135053,
    )
    checks.check("finite side mass at s=5/2 is below 1/5", side_upper < Fraction(1, 5))

    tail = Fraction(ROOT**2 * 653, 3 * (CUTOFF - 1) * 12247)
    checks.check("rational square bounds for the infinite tail", ROOT < 653**2 and 12247**2 < CUTOFF - 1)
    checks.check("complete side mass upper bound is below 22", tail < Fraction(43, 2) and Fraction(1, 5) + tail < 22)
    checks.check(
        "dominant fraction exceeds every adequate threshold for s>=5/2",
        1 - Fraction(23, 5750000) == Fraction(249999, 250000)
        and Fraction(240000, 240001) < Fraction(249999, 250000),
    )

    # Check the classification against separate direct paths on a small domain.
    small_limit = 20001
    small_side, small_count = census(3077, small_limit)
    direct_side, direct_count = [], 0
    for start in range(1, small_limit + 1, 2):
        endpoint, _, _, last = first_hit(start, 3077)
        if endpoint == 3077 and last is not None:
            if step(last)[1] == 1:
                direct_count += 1
            else:
                direct_side.append(start)
    checks.check("memoized classification matches literal small-domain paths", (small_side, small_count) == (direct_side, direct_count))

    limit = 1000000 if args.quick else CUTOFF
    actual_side, actual_main_count = census(ROOT, limit)
    checks.check(
        f"all odd sources through {limit} have exactly the retained side list",
        actual_side == [start for start in side_starts if start <= limit],
    )
    if args.quick:
        print("QUICK: the full census through 150000000 was not run.")
    else:
        checks.check("complete dominant source count is 517684", actual_main_count == data["main_count"] == 517684)
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
