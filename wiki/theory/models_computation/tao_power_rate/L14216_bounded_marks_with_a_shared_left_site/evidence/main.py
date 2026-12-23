"""Check the affine lifts and first common sites of pairs with a shared left site.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/evidence/main.py
Allow several seconds. Use exact integers with the repository's shortcut map.
Both modes check the signed prefixes and the 1,536 pairs at length 17. Full
mode adds lengths 43 and 97 for 10,752 pairs in all. No data files are needed.
These checks do not establish any asymptotic frequency or time estimate.
"""

from __future__ import annotations

from tools import Checker, evidence_parser, t_step


def signed_path(x: int, steps: int) -> list[int]:
    """Extend the two shortcut formulas to the negative reference starts."""
    path = [x]
    for _ in range(steps):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        path.append(x)
    return path


def to_one(x: int) -> list[int]:
    """Trace a positive sample to one, failing on an exhausted step bound."""
    path = [x]
    for _ in range(20_000):
        if path[-1] == 1:
            break
        path.append(t_step(path[-1]))
    if path[-1] != 1:
        raise RuntimeError(f'Step bound exhausted at start {x}')
    return path


def matches_lift(path: list[int], reference: list[int], scale: int) -> bool:
    """Compare each state to the signed path plus its affine displacement."""
    steps = len(reference) - 1
    if len(path) <= steps:
        return False
    for j, site in enumerate(reference):
        if path[j] != site + (scale << (steps - j)) or path[j] <= 85:
            return False
        if site % 2:
            scale *= 3
    return True


def check_sample(
    checker: Checker,
    length: int,
    bits: int,
    width: int,
    expected: tuple[int, int, int, int],
) -> None:
    """Check every parameter and index in one specified block."""
    base = 2 * length + 24
    size = 2**bits
    pairs = meetings = via_85 = families = 0
    checker.check(
        f'Width at length {length}', width**5 <= length**3 < (width + 1) ** 5
    )
    left_ref = signed_path(-241, 39 + 3 * length)
    right_ref = signed_path(-1445, 40 + 3 * length)
    for z in range(size, 2 * size):
        previous = None
        selected = 0
        for m in range(length - width, length + 1):
            h = 39 + 3 * m
            scale = 3 ** (base - 22 - 2 * m) * z
            x = (scale << h) - 241
            left = to_one(x)
            right = to_one(6 * x + 1)
            if not (
                x % 18 == 11
                and matches_lift(left, left_ref[: h + 1], scale)
                and matches_lift(right, right_ref[: h + 2], 3 * scale)
                and left[h] == 3**base * z - 5
                and right[h + 1] == 3 ** (base + m - 2) * z - 1
                and sum(v % 2 for v in left[:h]) == 22 + 2 * m
                and sum(v % 2 for v in right[: h + 1]) == 19 + 3 * m
                and (previous is None or left[18] == previous)
            ):
                checker.check(f'Lift at {(length, z, m)}', False)
                return
            previous = left[15]
            pairs += 1

            # Check the parent test against the intersection of the actual paths.
            common = set(left).intersection(right)
            opposite = (5 in left and 16 in right) or (16 in left and 5 in right)
            subset = (5 in left and 85 in right) or (85 in left and 5 in right)
            if opposite != (common == {8, 4, 2, 1}) or (subset and not opposite):
                checker.check(f'First common site at {(length, z, m)}', False)
                return
            meetings += opposite
            selected += subset
        via_85 += selected
        families += selected >= 2
    checker.check(f'Length {length}, all {pairs} affine pairs', pairs == expected[0])
    checker.check(
        f'{meetings} first meetings at 8, {via_85} via 5 and 85, '
        f'{families} parameters with at least two such pairs',
        (meetings, via_85, families) == expected[1:],
    )


def main() -> int:
    """Check the signed reference data and the selected positive samples."""
    args = evidence_parser('Check pairs with a shared left site.').parse_args()
    checker = Checker()
    for x, steps, target, odds in ((-241, 15, -5, 6), (-1445, 39, -1, 18)):
        path = signed_path(x, steps)
        checker.check(
            f'Signed prefix from {x} through step {steps}',
            path[-1] == target and sum(v % 2 for v in path[:-1]) == odds,
        )
    checker.check('Three-step lap', signed_path(-5, 3) == [-5, -7, -10, -5])
    checker.check('Fixed point', signed_path(-1, 1) == [-1, -1])
    check_sample(checker, 17, 8, 5, (1536, 142, 53, 13))
    if not args.quick:
        check_sample(checker, 43, 9, 9, (5120, 522, 238, 35))
        check_sample(checker, 97, 8, 15, (4096, 642, 256, 21))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
