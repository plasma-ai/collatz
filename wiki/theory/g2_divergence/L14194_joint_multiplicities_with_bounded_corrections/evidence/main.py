"""Check joint records for bounded corrections on translated intervals.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/evidence/main.py
Allow a few seconds in the repository environment. Use --quick to cap
both width exponents at 5 instead of 11 for prescribed offsets and 12
for the three-state rule. Both modes test the two-start state split.
Only integer arithmetic, the standard library and tools are needed.
The tests check the affine formula, parity words, drop bins, image
diameters and finite examples. They do not test asymptotic bounds.
"""

from __future__ import annotations

from collections import defaultdict
from math import comb

from tools import Checker, evidence_parser


def table(length: int, kind: int) -> list[tuple[int, int]]:
    """Prescribe the even and odd numerator offsets at every date."""
    if kind == 0:
        return [(0, 1)] * length
    if kind == 1:
        return [(2 * (i % 5) - 4, (6 * i + 1) % 10 - 6) for i in range(length)]

    # Choose the signs once, before iterating over the starting interval.
    rows = []
    y = 3
    for _ in range(length):
        odd = 1 if y % 4 == 3 else -1
        rows.append((0, odd))
        following = (3 * y + odd) // 2
        if following % 2 != 1 or 3 * following < 4 * y or (3 + odd) // 2 not in (1, 2):
            raise ArithmeticError('Changing signs at the reference path or at 1')
        y = following
    return rows


def verify(k: int, left: int, kind: int) -> tuple[int, int, int, int]:
    """Check one interval and return word, group, image and record counts."""
    steps = k * k.bit_length()
    if kind == 3:
        initial_count, initial_state, bound = 7, 2, 9
    else:
        rows = table(steps, kind)
        initial_count, initial_state = 0, 0
        bound = max(abs(b) for row in rows for b in row)

    groups: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    words = set()
    schedules = set()
    endpoints = set()
    records = set()
    for x in range(left, left + (1 << k)):
        y = x
        count, state = initial_count, initial_state
        word = 0
        schedule = []
        top, offset = 1, 0
        first, low = 0, 1
        largest_drop = 0
        for i in range(steps):
            e = y % 2
            if kind == 3:
                b = 2 + e * (3 + 2 * ((i + count + state) % 3))
                state = (i + 2 * state + e + count) % 3
                correction = (b - e) // 2
                if correction <= 0 or (correction > 1) != bool(e):
                    raise ArithmeticError(f'Correction fails to encode bit at {(x, i)}')
                if i < k:
                    schedule.append(correction)
            else:
                b = rows[i][e]
            if b % 2 != e or abs(b) > bound:
                raise ArithmeticError(f'Invalid offset at {(x, i)}')
            count += e
            y = ((1 + 2 * e) * y + b) // 2
            if i >= k:
                continue

            # Only the odd count since the start enters the multiplier.
            r = i + 1
            word += e << i
            top *= 3**e
            offset = offset * 3**e + (b << i)
            if not (
                top == 3 ** (count - initial_count)
                and (y << r) == top * x + offset
                and abs(offset) <= bound * top * ((1 << r) - 1)
            ):
                raise ArithmeticError(f'Affine formula at {(x, r)}')
            if top << first < low << r:
                first, low = r, top

            # Clear negative shifts using r + d >= 0, since top <= 4**r.
            d = r - (top - 1).bit_length()
            if not (top << (r + d) <= 1 << (2 * r) < top << (r + d + 1)):
                raise ArithmeticError(f'Drop bin at {(x, r)}')
            largest_drop = max(largest_drop, d)
            if d >= 0:
                groups[r, d].append((count - initial_count, y))

        # The minimum includes date zero and is found by cross multiplication.
        d = first - (low - 1).bit_length()
        if d != largest_drop or not (low << d <= 1 << first < low << (d + 1)):
            raise ArithmeticError(f'Minimum bin at {x}')
        if x == 3 and kind == 2 and y * 3**steps < 3 * 4**steps:
            raise ArithmeticError('Growth of the reference path')
        words.add(word)
        if kind == 3:
            schedules.add(tuple(schedule))
        endpoints.add(y)
        records.add((y, count, state))

    if len(words) != 1 << k or (kind == 3 and len(schedules) != 1 << k):
        raise ArithmeticError(f'Repeated word or schedule at {(k, left, kind)}')
    for (r, d), group in groups.items():
        counts, values = zip(*group, strict=True)
        j = counts[0]
        if not (
            len(set(counts)) == 1
            and len(group) == comb(r, j) * (1 << (k - r))
            and max(values) - min(values) <= (1 + 2 * bound) << (k - d)
        ):
            raise ArithmeticError(f'Count, size or diameter at {(k, left, kind, r, d)}')
    return len(words), len(groups), len(endpoints), len(records)


def check_state_split(checker: Checker) -> None:
    """Change the state update and compare two starts through date three."""
    records = [(4, 7, 2), (9, 7, 2)]
    for i in range(3):
        if i == 2:
            checker.check('Same integer and count', records == [(9, 8, 0), (9, 8, 1)])
        following = []
        for y, count, state in records:
            e = y % 2
            b = 2 + e * (3 + 2 * ((i + count + state) % 3))
            z = (i + state + e + count) % 3
            following.append(((3**e * y + b) // 2, count + e, z))
        records = following
    checker.check('Different continuations', [y for y, _, _ in records] == [17, 18])


def replay(checker: Checker, max_k: int, stateful: bool) -> None:
    """Compare the finite runs with the independent count of nonnegative bins."""
    starts = groups = images = records = 0
    label = 'Three states' if stateful else 'Prescribed offsets'
    for k in range(1, max_k + 1):
        if stateful:
            origins, kinds = (1, -(5**37), 7**53), (3,)
        else:
            origins, kinds = (1, -(1 << (k - 1)), 5**61, -(3**97)), (0, 1, 2)
        for left in origins:
            for kind in kinds:
                n, g, u, v = verify(k, left, kind)
                starts += n
                groups += g
                images += u
                records += v

    runs = 3 if stateful else 12
    expected = runs * sum(
        (max_k + 1 - r) * sum(3**j <= 2**r for j in range(r + 1))
        for r in range(1, max_k + 1)
    )
    checker.check(
        f'{label} through k = {max_k}, {starts} starts and {groups} groups',
        starts == runs * ((2 << max_k) - 2) and groups == expected,
    )
    if max_k == 5:
        totals = (186, 87, 135, 148) if stateful else (744, 348, 281, 359)
    else:
        totals = (24570, 804, 2610, 3014) if stateful else (49128, 2556, 4156, 5379)
    checker.check(
        f'{label}, {images} images and {records} records',
        (starts, groups, images, records) == totals,
    )


def main() -> int:
    """Run the two-start test and the translated intervals in the selected range."""
    args = evidence_parser('Check joint records with bounded corrections.').parse_args()
    checker = Checker()
    check_state_split(checker)
    replay(checker, 5 if args.quick else 11, False)
    replay(checker, 5 if args.quick else 12, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
