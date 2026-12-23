"""Check both L2536 counterexamples, their L2532 target and a positive control.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L2536_height_guarded_placement_count/evidence/main.py
Expect a few seconds or less. Use --quick to omit the second counterexample.
Only integer arithmetic, the standard library and repository tools are used.
The three run lists are rational examples, with no ordinary source.
"""

from itertools import accumulate, product
from math import gcd

from tools import Checker, evidence_parser

Word = tuple[int, ...]
TARGET = (0, 6, 1, 4, 4, 1, 1, 2, 3, 2)


def binary(runs: Word) -> Word:
    """Expand the runs as alternating pairs followed by a reset."""
    return tuple(gap for r in runs for gap in (1, 2) * r + (2,))


def phases(word: Word, det: int) -> list[int]:
    """Compute every rotated numerator and check the cyclic valuations."""
    nums = []
    for i in range(len(word)):
        rho, scale = 0, 1
        for gap in word[i:] + word[:i]:
            rho = 3 * rho + scale
            scale <<= gap
        nums.append(rho)
    for i, gap in enumerate(word):
        if nums[i] <= det or nums[i] % 2 == 0:
            raise ArithmeticError('Expected odd numerator above the determinant')
        if 3 * nums[i] + det != 2**gap * nums[(i + 1) % len(word)]:
            raise ArithmeticError('Invalid cyclic step')
    return nums


def check_box(check: Checker, runs: Word, caps: Word, lifts: Word) -> None:
    """Verify both endpoints of each cap and enumerate the whole box."""
    n, total = len(runs), sum(runs)
    k, a = 2 * total + n, 3 * total + 2 * n
    det = 2**a - 3**k
    u = tuple(gap for r in runs for gap in (1, 1) + (2, 1) * (r - 1) + (3,))
    w = binary(runs)
    p, q = phases(u, det), phases(w, det)
    g = gcd(det, p[0])
    print(f'runs {runs}, G = {g}, rho_w mod G = {q[0] % g}')
    check.check(
        'Positive runs and correct totals',
        min(runs) > 0 and det > 0 and len(u) == len(w) == k and sum(u) == sum(w) == a,
    )
    check.check(
        'Primitive singular source',
        len(set(p)) == k and 1 < g < det and q[0] % g != 0 and gcd(g, 9) == 1,
    )

    cuts = [2 * t + i for i, t in enumerate(accumulate(runs))]
    heights = [q[j] + 5 * det for j in cuts]
    bound = 7 * max(heights)
    rows = []
    for j, h, cap in zip(cuts, heights, caps, strict=True):
        left, right = 6 * h * 9**cap, bound * 8**cap
        if not (0 <= cap <= 4 and left < right and 9 * left >= 8 * right):
            raise ArithmeticError(f'Incorrect cap at reset {j}')
        b = 2 ** sum(w[:j]) * 3 ** (k - j - 1)
        rows.append([b * 8**d * 9 ** (4 - d) % g for d in range(cap + 1)])
    residues = [sum(row) % g for row in product(*rows)]
    print(f'caps {caps}, size {len(residues)}, zeros {residues.count(0)}')
    if not lifts:
        check.check(
            'Control has four solutions',
            g == 1307551
            and len(residues) == 216
            and residues.count(0) == 4
            and all(caps[i - 1] <= r for i, r in enumerate(runs)),
        )
        return

    check.check(
        'No zero even without cyclic constraints',
        g == 275863 and len(residues) == 138240 and 0 not in residues,
    )
    check.check(
        'Residues divisible by 39409 in product order',
        tuple(s // 39409 for s in residues if s % 39409 == 0) == lifts,
    )
    v = binary(TARGET)
    y = phases(v, det)
    check.check(
        'Same totals and primitive target',
        (n, total) == (10, 24)
        and len(TARGET) == n
        and min(TARGET) >= 0
        and sum(TARGET) == total
        and len(v) == len(set(y)) == k
        and sum(v) == a,
    )
    check.check(
        'Full gcd and strict maximum descent',
        gcd(det, y[0]) == g and max(y) < 717 * det < 746 * det < max(p),
    )


def main() -> int:
    """Check the run lists, displacement caps and ordered residue quotients."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_box(
        check,
        (1, 1, 3, 3, 2, 3, 4, 1, 2, 4),
        (2, 4, 3, 3, 3, 2, 1, 2, 3, 1),
        (1, 4, 2, 3, 3),
    )
    if args.quick:
        print('Quick mode omits the second counterexample.')
    else:
        check_box(
            check,
            (1, 2, 2, 3, 1, 3, 3, 4, 1, 4),
            (2, 3, 3, 2, 4, 3, 3, 1, 2, 1),
            (2, 2, 4, 1, 4),
        )
    check_box(check, (1, 2, 2, 3, 2, 2), (2, 2, 2, 1, 1, 1), ())
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
