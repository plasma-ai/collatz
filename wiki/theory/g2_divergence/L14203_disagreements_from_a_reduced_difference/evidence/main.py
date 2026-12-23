"""Check integer recurrences and the rational exceptions for paired shortcuts.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/evidence/main.py
Allow a few seconds. Use --quick for smaller ranges. Both modes use
integer arithmetic and the repository shortcut map. There are no
external inputs. These checks concern the finite identities only.
"""

from __future__ import annotations

from itertools import combinations, pairwise, product
from math import comb, gcd

from tools import Checker, evidence_parser, t_step


def track(x: int, denominator: int, n: int) -> list[tuple[int, int]]:
    """Return the numerator and prior odd count at every cut."""
    a = 0
    cuts = [(x, a)]
    for _ in range(n):
        a += x % 2
        x = t_step(x, b=denominator)
        cuts.append((x, a))
    return cuts


def comparison(
    left: list[tuple[int, int]], right: list[tuple[int, int]], denominator: int
) -> bool:
    """Check integrality, mark support and the recurrence after deleting zeros."""
    delta = left[0][0] - right[0][0]
    common = gcd(delta, denominator)
    p, q = delta // common, denominator // common
    values = []
    powers = []
    errors = []
    marks = 0
    for i, ((x, a), (y, b)) in enumerate(zip(left, right, strict=True)):
        d = max(a, b)
        numerator = 3 ** (d - a) * x - 3 ** (d - b) * y
        z, remainder = divmod(q * numerator, denominator)
        if remainder or (2**i * z - 3**d * p) % q:
            return False
        if z == 0 and x != y and (a == b or q != 3**d):
            return False
        if i:
            old_x, old_a = left[i - 1]
            old_y, old_b = right[i - 1]
            u, v = old_x % 2, old_y % 2
            marked = u != v or (u == v == 1 and old_a != old_b)
            marks += int(marked)
            error = q * (3 ** (d - a) * u - 3 ** (d - b) * v)
            if bool(error) != marked or abs(error) > q * 3**marks:
                return False
            if 2 * z != 3 ** (d - powers[-1]) * values[-1] + error:
                return False
            errors.append(error)
        values.append(z)
        powers.append(d)

    keep = [i for i, z in enumerate(values) if z]
    if left[-1][0] != right[-1][0] and q == 1 and len(keep) != len(values):
        return False
    # Expand the compressed recurrence in its own time coordinate.
    total = sum(powers[j + 1] - powers[j] for j in keep[:-1])
    partial = 3**total * p
    changes = 0
    for i, (j, k) in enumerate(pairwise(keep)):
        error = errors[j]
        if k > j + 1:
            error += errors[k - 1]
        changes += int(error != 0)
        total -= powers[j + 1] - powers[j]
        partial += 2**i * 3**total * error
        if partial != 2 ** (i + 1) * 3**total * values[k]:
            return False
    return changes <= marks and partial % 2 ** (len(keep) - 1) == 0


def check_comparisons(checker: Checker, limit: int) -> None:
    """Allow meetings and a common denominator larger than the reduced one."""
    for denominator in (1, 15):
        paths = [track(x, denominator, 24) for x in range(1, limit + 1)]
        count = 0
        for left, right in combinations(paths, 2):
            if not comparison(left, right, denominator):
                case = left[0][0], right[0][0], denominator
                checker.check(f'Comparison at {case}', False)
                return
            count += 1
        checker.check(
            f'{count} pairs over denominator {denominator} through 24 steps',
            count == comb(limit, 2),
        )


def check_exceptions(checker: Checker, width: int, cap: int) -> None:
    """Reconstruct both words, pass through a zero run and leave it."""
    words = [
        dates
        for length in range(cap + 1)
        for dates in combinations(range(width), length)
    ]
    count = 0
    n = width + 1
    for left, right in product(words, repeat=2):
        a, b = len(left), len(right)
        if a == b:
            continue
        d = max(a, b)
        q = 3**d
        # Pad by one even departure and use terminal scale one.
        paths = []
        for dates in (left, right):
            offset = sum(2**t * 3 ** (d - j) for j, t in enumerate(dates, 1))
            path = track(2**n * q - offset, q, n + 1)
            odd = tuple(i for i, (x, _) in enumerate(path[:n]) if x % 2)
            if odd != dates or path[n] != (q * 3 ** len(dates), len(dates)):
                checker.check(f'Inversion for {dates} over {q}', False)
                return
            paths.append(path)
        first, second = paths
        p = first[0][0] - second[0][0]
        union = sorted(set(left + right))
        if p % 3 == 0 or 2 ** union[-1] > abs(p) * (1 + q) ** (2 * d - 2):
            checker.check(f'Numerator and date bound for {left}, {right}', False)
            return
        zeros = [
            i
            for i, ((x, u), (y, v)) in enumerate(zip(first, second, strict=True))
            if x * 3**v == y * 3**u
        ]
        if zeros != list(range(union[-1] + 1, n + 1)):
            checker.check(f'Zero cuts for {left}, {right}', False)
            return
        # End once inside the zero run, then one step after it.
        if not comparison(first[:-1], second[:-1], q) or not comparison(
            first, second, q
        ):
            checker.check(f'Compression for {left}, {right}', False)
            return
        count += 1
    expected = len(words) ** 2 - sum(comb(width, i) ** 2 for i in range(cap + 1))
    checker.check(f'{count} ordered pairs with unequal odd counts', count == expected)


def check_shifted(checker: Checker, limit: int, count: int) -> None:
    """Split the marked errors with the current sign first."""
    paths = [track(x, 1, 12) for x in range(1, limit + 1)]
    units = [path for path in paths if path[0][0] % 3]
    checked = skipped = 0
    for left, right, lead in product(paths, units, range(1, 4)):
        if left[-1] == (right[-1][0], lead + right[-1][1]):
            skipped += 1
            continue
        case = left[0][0], right[0][0], lead
        top = max(left[-1][1], lead + right[-1][1])
        initial = 3**lead * left[0][0] - right[0][0]
        partial = 3 ** (top - lead) * initial
        for i, ((x, a), (y, b)) in enumerate(zip(left, right, strict=True)):
            b += lead
            expected = 2**i * (3 ** (top - a) * x - 3 ** (top - b) * y)
            if not partial or partial != expected:
                checker.check(f'Shifted cut {i} at {case}', False)
                return
            u, v = x % 2, y % 2
            if i == 12 or (u == v and (not u or a == b)):
                continue
            terms = []
            if u:
                terms.append(2**i * 3 ** (top - a - 1))
            if v:
                terms.append(-2**i * 3 ** (top - b - 1))
            if partial < 0:
                terms.reverse()
            for term in terms:
                partial += term
                if not partial:
                    checker.check(f'Split term {i} at {case}', False)
                    return
        checked += 1
    checker.check(
        f'{checked} shifted pairs with different final state-count pairs',
        checked + skipped == 3 * limit * (limit - limit // 3) and checked == count,
    )

    nonunits = 0
    for n in range(2, 65, 2):
        x = (2**n - 1) // 3
        y = 9 * x + 3
        left, right = track(x, 1, n), track(y, 1, n)
        if left[1:] != [(2**j, 1) for j in reversed(range(n))] or right[1:] != [
            (3 * 2**j, 0) for j in reversed(range(n))
        ]:
            checker.check(f'Nonunit at lead two, length {n}', False)
            return
        nonunits += 1
    checker.check('One mark at lead two for every even length through 64', nonunits == 32)


def main() -> int:
    """Run the finite comparisons and the inverse construction."""
    args = evidence_parser('Check reduced differences.').parse_args()
    checker = Checker()
    check_comparisons(checker, 16 if args.quick else 64)
    check_exceptions(checker, 4 if args.quick else 7, 3 if args.quick else 4)
    check_shifted(checker, 8 if args.quick else 32, 139 if args.quick else 2041)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
